# HA Sidebar Manager

![HACS](https://img.shields.io/badge/HACS-Custom-orange.svg)
![Home Assistant](https://img.shields.io/badge/Home%20Assistant-2026.5%2B-blue.svg)
![Version](https://img.shields.io/badge/Version-0.4.1-green.svg)

Пользовательская интеграция Home Assistant, позволяющая добавлять любые внутренние страницы HA в качестве собственных записей в боковой панели. Редактирование YAML не требуется — всё настраивается через интерфейс HA.

> **Что добавлено в этом форке:** выполнен перевод на русский язык и добавлена функция назначения иконок в верхнюю или нижнюю группу боковой панели.

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=DemonIOI&repository=ha-sidebar-manager&category=integration)

---

## Возможности

- Добавление подстраниц инструментов разработчика в боковую панель (Состояние, Службы, Шаблон, События, YAML, Статистика)
- Добавление любой внутренней ссылки Home Assistant в боковую панель
- Свободный выбор заголовка и иконки
- Опциональное ограничение записи только для администраторов
- Одновременная поддержка нескольких записей
- Редактирование и удаление записей в любое время
- Опциональное размещение записи в нижнем блоке боковой панели (Системный)

---

## Установка через HACS

### Простая установка (рекомендуется)
Нажмите на кнопку выше и следуйте инструкциям в Home Assistant.

### Ручная установка через HACS
1. Открыть HACS
2. Нажать на три точки в правом верхнем углу и выбрать «Пользовательские репозитории»
3. Ввести `https://github.com/DemonIOI/ha-sidebar-manager`, выбрать категорию «Интеграция» и добавить
4. Найти «HA Sidebar Manager» в HACS и установить
5. Перезапустить Home Assistant

---

## Ручная установка

1. Скачать папку `custom_components/hasidebarmanager` из этого репозитория
2. Скопировать папку в `/config/custom_components/hasidebarmanager`
3. Перезапустить Home Assistant

---

## Настройка

1. В Home Assistant перейти в «Настройки» > «Устройства и службы»
2. Нажать «Добавить интеграцию» и найти «HA Sidebar Manager»
3. Выбрать тип записи: Инструменты разработчика или Пользовательская
4. Указать заголовок, иконку и целевой URL
5. Сохранить

Каждая запись сразу появится в боковой панели. Для редактирования нажмите «Настроить» на соответствующей записи.

---

## Нижний блок боковой панели

По умолчанию HA помещает все пользовательские записи в **верхнюю** группу боковой панели — нижний «Системный блок» (Настройки, Уведомления, Профиль) зарезервирован HA и недоступен через нативный API.

В настройках каждой записи есть переключатель **«Показывать в нижнем блоке»** — включите его, и запись переедет в нижний блок:

![Где включить «Показывать в нижнем блоке»](docs/sidebar-bottom-toggle.png)

Так иконка выглядит в системной области боковой панели:

![Иконка в нижнем (системном) блоке](docs/sidebar-bottom-group.png)

Чтобы фича работала, интеграция автоматически:
- подгружает встроенный плагин [custom-sidebar](https://github.com/elchininet/custom-sidebar) (Apache-2.0, встроен в интеграцию — отдельная установка не требуется);
- поддерживает управляемый блок `extendable_configs.hasidebarmanager` в файле `/config/www/custom-sidebar-config.yaml` (править вручную не нужно).

Никаких правок `configuration.yaml` не требуется — всё работает «из коробки» после установки интеграции и перезапуска HA.

Если у вас уже установлен `custom-sidebar` отдельно — интеграция обнаружит это и не будет подгружать свою копию, конфликт исключён. В safe mode HA отключает extra-модули, поэтому фича временно не работает (как и весь `custom-sidebar`).

> ⚠️ Фича работает только в веб-интерфейсе Home Assistant. В мобильном приложении HA (Companion App) перенос в нижний блок пока **не работает** — там иконки остаются в верхней группе.

---

## Примечания

- Работает только с внутренними ссылками Home Assistant (например, `/lovelace/0`, `/developer-tools/state`)
- Внешние URL не поддерживаются
- Протестировано с Home Assistant 2026.5 и 2026.6
- Для переноса в нижний блок требуется `ruamel.yaml` (ставится автоматически)

---

## Благодарности и авторы

Этот проект — **вайбкод** (vibe coding): собран и доработан с помощью AI-ассистента на основе существующих открытых наработок.

Огромная благодарность:

- **ArnaudFeld** — оригинальный автор интеграции [ha-sidebar-manager](https://github.com/ArnaudFeld/ha-sidebar-manager), на которой основан этот форк
- **Villhellm** — оригинальный автор плагина custom-sidebar
- **galloween** — поддерживал форк оригинального custom-sidebar
- **elchininet** — текущий мейнтейнер [custom-sidebar](https://github.com/elchininet/custom-sidebar), версия которого (v16.1.0, Apache-2.0) встроена в эту интеграцию

---
---

# HA Sidebar Manager

![HACS](https://img.shields.io/badge/HACS-Custom-orange.svg)
![Home Assistant](https://img.shields.io/badge/Home%20Assistant-2026.5%2B-blue.svg)
![Version](https://img.shields.io/badge/Version-0.4.1-green.svg)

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
4. Search for "HA Sidebar Manager" in HACS and install it
5. Restart Home Assistant

---

## Manual Installation

1. Download the folder `custom_components/hasidebarmanager` from this repository
2. Copy the folder to `/config/custom_components/hasidebarmanager`
3. Restart Home Assistant

---

## Setup

1. In Home Assistant go to "Settings" > "Devices and Services"
2. Click "Add Integration" and search for "HA Sidebar Manager"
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