# Codex OAuth (OpenClaw) — демонстрационный модуль

Этот каталог содержит демонстрационный Python‑фрагмент, который повторяет логику **Codex OAuth** из OpenClaw и показывает **дальнейшее использование модели** через CLI. Код рассчитан на перенос в другие проекты и не хранит секреты — все учетные данные остаются в профилях OpenClaw.

## Содержимое

- `codex_oauth_demo.py` — минимальный Python‑скрипт, который:
  - запускает OAuth‑вход для провайдера `openai-codex`;
  - отправляет одно сообщение в модель `openai-codex/gpt-5.2` через `openclaw agent`.

## Требования

- Установленный OpenClaw CLI (`openclaw`).
- Доступ к OAuth‑входу ChatGPT/Codex (подписка).

## Быстрый запуск

```bash
python3 codex_oauth_demo.py
```

Скрипт:
1) выполнит `openclaw models auth login --provider openai-codex`;
2) отправит сообщение через `openclaw agent --message ... --model openai-codex/gpt-5.2`.

### Пропустить логин (если уже аутентифицированы)

```bash
python3 codex_oauth_demo.py --skip-login
```

### Указать модель и текст запроса

```bash
python3 codex_oauth_demo.py \
  --model openai-codex/gpt-5.2 \
  --message "Сформируй список ключевых компонентов проекта"
```

## Встраивание в другой проект

1. Скопируйте файл `codex_oauth_demo.py` в нужный репозиторий.
2. При необходимости замените `openclaw` в параметре `--cli` на абсолютный путь к бинарю.
3. Используйте методы класса `OpenClawCodexOAuth` как обертку для ваших сценариев:
   - `login_codex_oauth()` — запускает OAuth‑вход.
   - `send_agent_message(message, model)` — отправляет запрос в Codex модель.

## Примечания

- OAuth‑токены сохраняются в профилях OpenClaw, поэтому скрипт не управляет ими напрямую.
- Для промышленного использования рекомендуются явные ограничения доступа и аудит доступа к профилям.
