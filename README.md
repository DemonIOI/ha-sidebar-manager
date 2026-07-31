# HA Sidebar Manager

![HACS](https://img.shields.io/badge/HACS-Custom-orange.svg)
![Home Assistant](https://img.shields.io/badge/Home%20Assistant-2026.5%2B-blue.svg)
![Version](https://img.shields.io/badge/Version-0.4.1-green.svg)

Пользовательская интеграция Home Assistant, позволяющая добавлять любые внутренние страницы HA в качестве собственных записей в боковой панели. Редактирование YAML не требуется — всё настраивается через интерфейс HA.

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=arnaudfeld&repository=ha-sidebar-manager&category=integration)

---

## Возможности

- Добавление подстраниц инструментов разработчика в боковую панель (Состояние, Службы, Шаблон, События, YAML, Статистика)
- Добавление любой внутренней ссылки Home Assistant в боковую панель
- Свободный выбор заголовка и иконки
- Опциональное ограничение записи только для администраторов
- Одновременная поддержка нескольких записей
- Редактирование и удаление записей в любое время

---

## Установка через HACS

### Простая установка (рекомендуется)
Нажмите на кнопку выше и следуйте инструкциям в Home Assistant.

### Ручная установка через HACS
1. Открыть HACS
2. Нажать на три точки в правом верхнем углу и выбрать «Пользовательские репозитории»
3. Ввести `https://github.com/arnaudfeld/ha-sidebar-manager`, выбрать категорию «Интеграция» и добавить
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

## Примечания

- Работает только с внутренними ссылками Home Assistant (например, `/lovelace/0`, `/developer-tools/state`)
- Внешние URL не поддерживаются
- Протестировано с Home Assistant 2026.5 и 2026.6

---

## Лицензия

MIT License. Подробности в [LICENSE](LICENSE).

---
---

# HA Sidebar Manager

![HACS](https://img.shields.io/badge/HACS-Custom-orange.svg)
![Home Assistant](https://img.shields.io/badge/Home%20Assistant-2026.5%2B-blue.svg)
![Version](https://img.shields.io/badge/Version-0.4.1-green.svg)

A custom Home Assistant integration that lets you add any internal HA page as its own entry in the sidebar. No YAML editing required, everything is configured through the HA interface.

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=arnaudfeld&repository=ha-sidebar-manager&category=integration)

---

## Features

- Add Developer Tools subpages directly to the sidebar (States, Services, Template, Events, YAML, Statistics)
- Add any internal Home Assistant URL as a sidebar entry
- Freely choose title and icon
- Optionally restrict entries to administrators only
- Multiple entries supported simultaneously
- Entries can be edited or deleted at any time

---

## Installation via HACS

### Easy installation (recommended)
Click the button above and follow the instructions in Home Assistant.

### Manual HACS installation
1. Open HACS
2. Click the three dots in the top right and select "Custom repositories"
3. Enter `https://github.com/arnaudfeld/ha-sidebar-manager`, select category "Integration" and add it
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

## Notes

- Only works with internal Home Assistant URLs (e.g. `/lovelace/0`, `/developer-tools/state`)
- External URLs are not supported
- Tested with Home Assistant 2026.5 and 2026.6

---

## License

MIT License. See [LICENSE](LICENSE) for details.