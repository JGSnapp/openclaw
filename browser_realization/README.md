# OpenClaw browser (openclaw‑managed) — демонстрационный модуль

Этот каталог содержит демонстрационный Python‑фрагмент для управления **openclaw‑managed** профилем браузера. Он оборачивает команды `openclaw browser` и дает удобный API для автоматизации, при этом оставляя доступ ко **всей функциональности CLI** через `run_raw()`.

## Содержимое

- `openclaw_browser_demo.py` — Python‑обертка над `openclaw browser`:
  - управление жизненным циклом (`status`, `start`, `stop`),
  - навигация/открытие (`open`, `navigate`),
  - снимки интерфейса (`snapshot`, `screenshot`),
  - действия (`click`, `type`, `press`, `hover`, `drag`, `select`, `scrollintoview`),
  - ожидания (`wait --text/--url/--fn`),
  - отладка (`console`, `errors`, `requests`),
  - cookies/storage,
  - сетевые/окруженческие параметры (`set offline/headers/credentials/geo/media/timezone/locale/device`).

## Требования

- Установленный OpenClaw CLI (`openclaw`).
- Включенный browser tool (`browser.enabled=true` в конфигурации OpenClaw).

## Быстрый запуск

```bash
python3 openclaw_browser_demo.py --url "https://example.com"
```

Скрипт:
1) проверит статус браузера;
2) запустит managed‑профиль `openclaw`;
3) откроет страницу;
4) сделает snapshot и полный screenshot.

## Встраивание в другой проект

1. Скопируйте `openclaw_browser_demo.py` в свой проект.
2. Импортируйте класс `OpenClawBrowser` и используйте методы‑обертки.
3. Для любого CLI‑подкомандного варианта используйте `run_raw([...])` — это дает доступ ко **всей** поверхности команд `openclaw browser`.

### Пример использования в коде

```python
from openclaw_browser_demo import OpenClawBrowser

browser = OpenClawBrowser(profile="openclaw")
browser.start()
browser.open_url("https://example.com")
browser.snapshot()
browser.click("12")
browser.type_text("23", "hello", submit=True)
```

## Примечания

- Профиль `openclaw` — изолированный, не затрагивает ваш обычный браузер.
- Для особых сценариев (удаленный CDP, прокси‑узлы) используйте тот же интерфейс и передайте нужные параметры через `run_raw()`.
