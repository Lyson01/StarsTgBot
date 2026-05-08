# Telegram Stars & Premium Bot

Бот на aiogram для продажи Telegram Stars и Telegram Premium с локальной SQLite-базой, Telegram Payments, ручной CLICK-заявкой для Узбекистана, промокодами, рефералкой и опциональной автовыдачей через MTProto-аккаунт.

## Возможности

- Каталог пакетов Stars и Premium.
- Геолокация для выбора языка, валюты и CLICK для `UZ`.
- Telegram Payments для карточных оплат.
- CLICK-ссылка и кнопка "Я оплатил" с уведомлением админа для ручной проверки.
- Промокоды с лимитом использований.
- Реферальные начисления после подтвержденной оплаты.
- Автовыдача Stars/Premium через Pyrogram, если настроен MTProto-аккаунт.
- Админ-команды `/stats`, `/promo`, `/broadcast`, `/done_<order_id>`.

## Установка

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Для разработки и тестов:

```powershell
python -m pip install -r requirements-dev.txt
```

## Настройка

1. Создай локальный файл `.env`.
2. Заполни обязательные переменные:
   - `BOT_TOKEN`
   - `ADMIN_IDS`
   - `TG_PAY_TOKEN`
   - `SUPPORT_USERNAME`
3. Для CLICK добавь `CLICK_SERVICE_ID`, `CLICK_TOKEN`, `WEBHOOK_URL`.
4. Для автовыдачи добавь `SENDER_API_ID`, `SENDER_API_HASH`, `SENDER_PHONE`.

Файл `sender.session` содержит Telegram-сессию MTProto-аккаунта. Его нельзя коммитить или передавать третьим лицам.

## Запуск

```powershell
python main.py
```

По умолчанию база хранится в `bot.db`. Путь можно переопределить через `DB_PATH`.

## Проверки

```powershell
python -m pytest
python -m ruff check .
python -m ruff format .
python -m compileall .
```

## Статусы заказов

- `pending` - заказ создан, оплата не подтверждена.
- `payment_claimed` - пользователь нажал "Я оплатил" для CLICK, нужна ручная проверка.
- `paid` - оплата подтверждена, выдача в процессе.
- `delivery_failed` - оплата подтверждена, автовыдача не прошла, нужна ручная выдача.
- `delivered` - товар выдан.

## Тесты

Тесты покрывают:

- успешную оплату и автовыдачу;
- повторную обработку `successful_payment`;
- провал автовыдачи и ручную команду `/done_<order_id>`;
- промокоды и лимит использований;
- CLICK-заявку без дублей уведомления;
- реферальное начисление без повторного начисления.
