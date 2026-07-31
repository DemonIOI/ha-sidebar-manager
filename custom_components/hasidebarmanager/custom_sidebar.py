"""Integration with the bundled `custom-sidebar` frontend plugin.

The plugin (vendored as ``frontend/custom-sidebar-plugin.js``) reads its
configuration from a fixed path ``/local/custom-sidebar-config.yaml``
(on disk ``<config>/www/custom-sidebar-config.yaml``) and re-shapes the
HA sidebar accordingly. Among other things, an ``order`` entry with
``bottom: true`` is moved into the lower fixed group (Settings /
Notifications / Profile).

Home Assistant has no native API to place a custom panel in that lower
group — it is hardcoded frontend chrome. The bundled plugin closes that
gap. This module:

* serves the plugin bundle as a static resource, and
* registers it globally on every page via ``add_extra_js_url`` (the
  programmatic equivalent of ``frontend.extra_module_url``), and
* maintains a managed ``extendable_configs.hasidebarmanager`` block
  inside the user's ``custom-sidebar-config.yaml`` so the user never
  has to hand-edit YAML.

All file IO is best-effort: a write failure logs a warning and never
breaks native panel registration — the panel simply stays in the
upper group (HA's default behaviour).
"""

from __future__ import annotations

import asyncio
import logging
import os
import shutil
import tempfile
from functools import partial
from pathlib import Path
from typing import Any

from homeassistant.components.frontend import (
    DATA_EXTRA_MODULE_URL,
    add_extra_js_url,
    remove_extra_js_url,
)
from homeassistant.components.http import StaticPathConfig
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant

from .const import (
    CONF_SIDEBAR_BOTTOM,
    CONF_TAB_TITLE,
    CS_BLOCK_KEY,
    CS_BUNDLE_FILENAME,
    CS_BUNDLE_URL_PATH,
    CS_CONFIG_FILENAME,
    DEFAULT_SIDEBAR_BOTTOM,
    DOMAIN,
)

LOGGER = logging.getLogger(f"custom_components.{DOMAIN}.custom_sidebar")

_BUNDLE_FLAG_KEY = f"{DOMAIN}_cs_bundle_served"
_BUNDLE_LOCK_KEY = f"{DOMAIN}_cs_bundle_lock"
_MODULE_FLAG_KEY = f"{DOMAIN}_cs_module_registered"

# A user-maintained custom-sidebar install would expose the plugin under a
# URL containing this substring. We avoid double-loading in that edge case.
_CS_URL_SUBSTRING = "custom-sidebar"

_BUNDLE_DIR = Path(__file__).parent / "frontend"


# --------------------------------------------------------------------------- #
# Bundle serving + global module registration
# --------------------------------------------------------------------------- #
async def ensure_bundle_served(hass: HomeAssistant) -> None:
    """Serve the bundled plugin JS as a static resource exactly once."""
    if hass.data.get(_BUNDLE_FLAG_KEY):
        return

    lock: asyncio.Lock = hass.data.setdefault(_BUNDLE_LOCK_KEY, asyncio.Lock())
    async with lock:
        if hass.data.get(_BUNDLE_FLAG_KEY):
            return

        bundle_path = str(_BUNDLE_DIR / CS_BUNDLE_FILENAME)
        if not os.path.exists(bundle_path):
            LOGGER.warning(
                "custom-sidebar bundle not found at %s; bottom-group feature disabled",
                bundle_path,
            )
            return

        try:
            await hass.http.async_register_static_paths(
                [
                    StaticPathConfig(
                        CS_BUNDLE_URL_PATH,
                        bundle_path,
                        cache_headers=False,
                    )
                ]
            )
        except RuntimeError as exc:
            msg = str(exc)
            if "already registered" not in msg and "will never be executed" not in msg:
                raise
            LOGGER.debug("Static path already registered: %s", msg)

        hass.data[_BUNDLE_FLAG_KEY] = True


def _is_already_loaded(hass: HomeAssistant) -> bool:
    """True if a custom-sidebar module is already registered globally."""
    url_manager = hass.data.get(DATA_EXTRA_MODULE_URL)
    if url_manager is None:
        return False
    try:
        urls = url_manager.urls  # type: ignore[attr-defined]
    except AttributeError:
        return False
    return any(_CS_URL_SUBSTRING in str(u) for u in urls)


async def register_module(hass: HomeAssistant) -> None:
    """Register the bundled plugin to load on every HA page.

    No-op if a custom-sidebar module is already registered (e.g. the user
    installed it separately via ``frontend.extra_module_url``); in that
    case we let the existing one drive the sidebar.
    """
    if hass.data.get(_MODULE_FLAG_KEY):
        return
    if _is_already_loaded(hass):
        LOGGER.info(
            "custom-sidebar module already registered globally; skipping bundled one"
        )
        hass.data[_MODULE_FLAG_KEY] = True
        return

    add_extra_js_url(hass, CS_BUNDLE_URL_PATH)
    hass.data[_MODULE_FLAG_KEY] = True


async def deregister_module(hass: HomeAssistant) -> None:
    """Remove the bundled plugin from the global module list."""
    if not hass.data.get(_MODULE_FLAG_KEY):
        return
    try:
        remove_extra_js_url(hass, CS_BUNDLE_URL_PATH)
    except Exception as exc:  # noqa: BLE001
        LOGGER.debug("Could not remove custom-sidebar module: %s", exc)
    hass.data[_MODULE_FLAG_KEY] = False


# --------------------------------------------------------------------------- #
# Config file (custom-sidebar-config.yaml) management
# --------------------------------------------------------------------------- #
def _config_path(hass: HomeAssistant) -> Path:
    return Path(hass.config.path("www", CS_CONFIG_FILENAME))


def _backup_path(hass: HomeAssistant) -> Path:
    return Path(
        hass.config.path("www", f"{CS_CONFIG_FILENAME}.bak.{DOMAIN}")
    )


def _load_yaml_sync(path: Path) -> Any:
    if not path.exists():
        return None
    from ruamel.yaml import YAML

    yaml = YAML()
    yaml.preserve_quotes = True
    # ruamel returns CommentedMap/CommentedSeq which preserve comments/order.
    with path.open("r", encoding="utf-8") as fh:
        return yaml.load(fh)


def _dump_yaml_sync(path: Path, doc: Any) -> None:
    from ruamel.yaml import YAML

    yaml = YAML()
    yaml.preserve_quotes = True
    yaml.width = 4096  # avoid line wrapping of long URLs/values
    with path.open("w", encoding="utf-8") as fh:
        yaml.dump(doc, fh)


def _build_order(entries: list[ConfigEntry]) -> list[dict[str, Any]]:
    """Build the managed ``order`` list from the integration's entries.

    Each entry maps to one custom-sidebar ``order`` item matched by href
    (the panel's ``frontend_url_path``). ``bottom`` controls group
    placement; we use ``exact: true`` because all our panels share the
    ``hasidebarmanager_`` prefix and default substring matching would
    collide.
    """
    items: list[dict[str, Any]] = []
    for entry in entries:
        data = entry.data
        panel_name = f"{DOMAIN}_{entry.entry_id[:8]}"
        bottom = bool(data.get(CONF_SIDEBAR_BOTTOM, DEFAULT_SIDEBAR_BOTTOM))
        items.append(
            {
                "item": f"/{panel_name}",
                "match": "href",
                "exact": True,
                "bottom": bottom,
            }
        )
    return items


def _ensure_extend_from_list(doc: Any) -> list:
    """Return ``extend_from`` as a list, creating it if needed."""
    ef = doc.get("extend_from")
    if ef is None:
        ef = []
        doc["extend_from"] = ef
    elif not isinstance(ef, list):
        ef = [ef]
        doc["extend_from"] = ef
    return ef


def _apply_managed_block(doc: Any, order: list[dict[str, Any]]) -> None:
    """Set ``extendable_configs.hasidebarmanager`` and register in extend_from."""
    extendable = doc.get("extendable_configs")
    if extendable is None:
        extendable = {}
        doc["extendable_configs"] = extendable
    extendable[CS_BLOCK_KEY] = {"order": order}

    ef = _ensure_extend_from_list(doc)
    if CS_BLOCK_KEY not in ef:
        ef.append(CS_BLOCK_KEY)


def _remove_managed_block(doc: Any) -> None:
    extendable = doc.get("extendable_configs")
    if isinstance(extendable, dict) and CS_BLOCK_KEY in extendable:
        del extendable[CS_BLOCK_KEY]
        if not extendable:
            del doc["extendable_configs"]
    ef = doc.get("extend_from")
    if isinstance(ef, list) and CS_BLOCK_KEY in ef:
        ef = [x for x in ef if x != CS_BLOCK_KEY]
        doc["extend_from"] = ef
        if not ef:
            del doc["extend_from"]


def _sync_sync(hass: HomeAssistant, entries: list[ConfigEntry]) -> None:
    path = _config_path(hass)
    path.parent.mkdir(parents=True, exist_ok=True)

    doc = _load_yaml_sync(path)
    if doc is None:
        # ruamel needs a CommentedMap root to preserve formatting on dump.
        from ruamel.yaml.comments import CommentedMap

        doc = CommentedMap()

    # One-time backup before our first write to an existing user file.
    backup = _backup_path(hass)
    if path.exists() and not backup.exists():
        try:
            shutil.copy2(path, backup)
        except OSError as exc:
            LOGGER.warning("Could not back up %s: %s", path, exc)

    order = _build_order(entries)
    if order:
        _apply_managed_block(doc, order)
    else:
        _remove_managed_block(doc)

    # Atomic write: temp file in the same dir, then os.replace.
    fd, tmp_name = tempfile.mkstemp(
        prefix=f".{CS_CONFIG_FILENAME}.", suffix=".tmp", dir=str(path.parent)
    )
    os.close(fd)
    tmp_path = Path(tmp_name)
    try:
        _dump_yaml_sync(tmp_path, doc)
        os.replace(tmp_path, path)
    except Exception:
        if tmp_path.exists():
            tmp_path.unlink(missing_ok=True)
        raise


def _remove_sync(hass: HomeAssistant) -> None:
    path = _config_path(hass)
    if not path.exists():
        return
    doc = _load_yaml_sync(path)
    if doc is None:
        return
    _remove_managed_block(doc)
    fd, tmp_name = tempfile.mkstemp(
        prefix=f".{CS_CONFIG_FILENAME}.", suffix=".tmp", dir=str(path.parent)
    )
    os.close(fd)
    tmp_path = Path(tmp_name)
    try:
        _dump_yaml_sync(tmp_path, doc)
        os.replace(tmp_path, path)
    except Exception:
        if tmp_path.exists():
            tmp_path.unlink(missing_ok=True)
        raise


# --------------------------------------------------------------------------- #
# Public async API
# --------------------------------------------------------------------------- #
async def sync(hass: HomeAssistant, entries: list[ConfigEntry]) -> None:
    """Reconcile the managed block with the current set of entries.

    Best-effort: logs a warning on failure, never raises.
    """
    try:
        await hass.async_add_executor_job(partial(_sync_sync, hass, entries))
    except Exception as exc:  # noqa: BLE001
        LOGGER.warning("Could not sync custom-sidebar config: %s", exc)


async def remove_managed(hass: HomeAssistant) -> None:
    """Remove the managed block (called when the last entry is unloaded)."""
    try:
        await hass.async_add_executor_job(partial(_remove_sync, hass))
    except Exception as exc:  # noqa: BLE001
        LOGGER.warning("Could not remove custom-sidebar managed block: %s", exc)
