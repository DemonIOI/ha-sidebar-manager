# Sidebar+

![HACS](https://img.shields.io/badge/HACS-Custom-orange.svg)
![Home Assistant](https://img.shields.io/badge/Home%20Assistant-2026.5%2B-blue.svg)
![Version](https://img.shields.io/github/v/release/DemonIOI/ha-sidebar-manager?include_prereleases&color=orange&label=version)

A custom Home Assistant integration that lets you add any internal HA page as its own entry in the sidebar. No YAML editing required, everything is configured through the HA interface.

> **Added in this fork:** Russian translation and a feature to place icons in the upper or bottom sidebar group.

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=DemonIOI&repository=ha-sidebar-manager&category=integration)

---

## Features

- Add Developer Tools subpages directly to the sidebar (States, Services, Template, Events, YAML, Statistics)
- Add any internal Home Assistant URL as a sidebar entry
- Freely choose title and icon
- Optionally restrict entries to administrators only
- Multiple entries supported simultaneously
- Entries can be edited or deleted at any time
- Optionally place an entry in the bottom (system) sidebar group

---

## Installation via HACS

### Easy installation (recommended)
Click the button above and follow the instructions in Home Assistant.

### Manual HACS installation
1. Open HACS
2. Click the three dots in the top right and select "Custom repositories"
3. Enter `https://github.com/DemonIOI/ha-sidebar-manager`, select category "Integration" and add it
4. Search for "Sidebar+" in HACS and install it
5. Restart Home Assistant

---

## Manual Installation

1. Download the folder `custom_components/hasidebarmanager` from this repository
2. Copy the folder to `/config/custom_components/hasidebarmanager`
3. Restart Home Assistant

---

## Setup

1. In Home Assistant go to "Settings" > "Devices and Services"
2. Click "Add Integration" and search for "Sidebar+"
3. Select entry type: Developer Tools or Custom
4. Set title, icon and target URL
5. Save

Each entry will appear in the sidebar immediately. To edit, click "Configure" on the respective entry.

---

## Bottom sidebar group

By default HA places every custom entry in the **upper** sidebar group — the lower "system" block (Settings, Notifications, Profile) is reserved by HA and not reachable through the native API.

Each entry has a **"Show in bottom group"** toggle — turn it on and the entry moves into the bottom group:

![Where to enable "Show in bottom group"](docs/sidebar-bottom-toggle.png)

Here is how the icon looks in the system area of the sidebar:

![Icon in the bottom (system) group](docs/sidebar-bottom-group.png)

To make it work, the integration automatically:
- loads the bundled [custom-sidebar](https://github.com/elchininet/custom-sidebar) plugin (Apache-2.0, bundled — no separate install);
- maintains a managed `extendable_configs.hasidebarmanager` block in `/config/www/custom-sidebar-config.yaml` (no manual editing).

No `configuration.yaml` edits are required — everything works out of the box after installing the integration and restarting HA.

> 💡 After toggling **"Show in bottom group"** on or off (or moving an entry from the bottom back to the top), **refresh the page** in your browser for the change to take effect — the sidebar is re-rendered on page load.

If you already have `custom-sidebar` installed separately, the integration detects it and skips its own copy — no conflict. In HA safe mode extra modules are disabled, so the feature is temporarily inactive (as is `custom-sidebar` itself).

> ⚠️ The feature only works in the Home Assistant web interface. In the HA mobile app (Companion App), moving entries to the bottom group is **not supported yet** — icons stay in the upper group there.

---

## Notes

- Only works with internal Home Assistant URLs (e.g. `/lovelace/0`, `/developer-tools/state`)
- External URLs are not supported
- Tested with Home Assistant 2026.5 and 2026.6
- Moving entries to the bottom group requires `ruamel.yaml` (installed automatically)

---

## Credits

This project is **vibe-coded**: assembled and refined with the help of an AI assistant based on existing open-source work.

Credits and huge thanks to:

- **ArnaudFeld** — original creator of the [ha-sidebar-manager](https://github.com/ArnaudFeld/ha-sidebar-manager) integration this fork is based on
- **Villhellm** — original creator of the custom-sidebar plugin
- **galloween** — forked the original custom-sidebar and maintained it for a while
- **elchininet** — current maintainer of [custom-sidebar](https://github.com/elchininet/custom-sidebar), whose version (v16.1.0, Apache-2.0) is bundled in this integration
