DOMAIN = "hasidebarmanager"

CONF_TAB_TITLE = "tab_title"
CONF_URL = "url"
CONF_ICON = "icon"
CONF_REQUIRE_ADMIN = "require_admin"
CONF_TEMPLATE_GROUP = "template_group"
CONF_TEMPLATE_ITEM = "template_item"
CONF_SIDEBAR_BOTTOM = "sidebar_bottom"

DEFAULT_ICON = "mdi:link"
DEFAULT_REQUIRE_ADMIN = True
DEFAULT_SIDEBAR_BOTTOM = False

TEMPLATE_GROUP_CUSTOM = "custom"
TEMPLATE_GROUP_DEVTOOLS = "developer_tools"

# custom-sidebar integration (bundled, Apache-2.0)
# The plugin reads its config from this fixed path on disk (/local/ -> /config/www/).
CS_CONFIG_FILENAME = "custom-sidebar-config.yaml"
CS_BLOCK_KEY = "hasidebarmanager"  # extendable_configs.<key>
CS_BUNDLE_FILENAME = "custom-sidebar-plugin.js"
CS_BUNDLE_URL_PATH = f"/{DOMAIN}_cs/{CS_BUNDLE_FILENAME}"

DEVTOOLS_TEMPLATES = {
    "state": {
        "url": "/config/developer-tools/state",
        "icon": "mdi:format-list-bulleted",
        "require_admin": True,
    },
    "service": {
        "url": "/config/developer-tools/service",
        "icon": "mdi:cog-play",
        "require_admin": True,
    },
    "template": {
        "url": "/config/developer-tools/template",
        "icon": "mdi:code-braces",
        "require_admin": True,
    },
    "event": {
        "url": "/config/developer-tools/event",
        "icon": "mdi:flash-outline",
        "require_admin": True,
    },
    "yaml": {
        "url": "/config/developer-tools/yaml",
        "icon": "mdi:code-json",
        "require_admin": True,
    },
    "statistics": {
        "url": "/config/developer-tools/statistics",
        "icon": "mdi:chart-bar",
        "require_admin": True,
    },
}
