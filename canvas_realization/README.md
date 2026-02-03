# OpenClaw canvas — демонстрационный модуль

Этот каталог содержит демонстрационный Python‑фрагмент для работы с **canvas** на узлах (macOS/iOS/Android/другие node‑устройства). Он оборачивает команды `openclaw nodes canvas` и подходит для переноса в другие проекты.

## Содержимое

- `openclaw_canvas_demo.py` — Python‑обертка над `openclaw nodes canvas`:
  - `present` / `hide` — показать или скрыть Canvas на узле,
  - `navigate` — перейти на URL,
  - `eval` — выполнить JavaScript,
  - `snapshot` — сделать снимок Canvas,
  - `a2ui push/reset` — отправить A2UI данные.

## Требования

- Установленный OpenClaw CLI (`openclaw`).
- Подключенный node‑устройство с поддержкой canvas.
- Доступ к canvas host (обычно `http://<gateway-host>:18793/__openclaw__/canvas/`).

## Быстрый запуск

```bash
python3 openclaw_canvas_demo.py --node "<node-id-or-name>" \
  --target "http://<gateway-host>:18793/__openclaw__/canvas/"
```

Скрипт:
1) открывает Canvas по указанному URL,
2) делает snapshot,
3) выполняет короткий JS (`document.title`).

## Встраивание в другой проект

1. Скопируйте `openclaw_canvas_demo.py` в свой проект.
2. Создайте экземпляр `OpenClawCanvas` с параметром `node`.
3. Используйте методы‑обертки для управления Canvas:

```python
from openclaw_canvas_demo import OpenClawCanvas

canvas = OpenClawCanvas(node="my-node")
canvas.present("http://gateway-host:18793/__openclaw__/canvas/")
canvas.a2ui_push_text("Hello from A2UI")
canvas.snapshot(fmt="png", max_width=1200)
```

## Примечания

- `canvas.navigate` принимает URL или локальный путь в рамках canvas host.
- Для A2UI можно передавать JSONL через `a2ui_push_jsonl(path)`.
