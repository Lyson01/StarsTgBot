# Telegram Stars & Premium Bot

Бот на aiogram для продажи Telegram Stars и Telegram Premium. Поддерживает Telegram Payments, ручную CLICK-заявку для Узбекистана, промокоды, рефералку, админ-команды и опциональную автовыдачу через MTProto-аккаунт.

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

Создай локальный файл `.env`. Он игнорируется Git и не должен попадать в репозиторий.

Обязательные переменные:

```env
BOT_TOKEN=...
ADMIN_IDS=6048168849
TG_PAY_TOKEN=...
SUPPORT_USERNAME=@support_username
```

Опциональные переменные:

```env
ENV=development
DB_PATH=bot.db
DB_BUSY_TIMEOUT_MS=5000
REDIS_URL=
REQUIRE_REDIS=0
LOG_CHANNEL_ID=0
CLICK_SERVICE_ID=
CLICK_TOKEN=
WEBHOOK_URL=https://yourdomain.com
SENDER_API_ID=0
SENDER_API_HASH=
SENDER_PHONE=
STARS_LOW_BALANCE=500
REF_PERCENT=5
MAX_ORDERS_PER_HOUR=10
```

Для production-запуска поставь `ENV=production` и настрой `REDIS_URL`; без Redis бот намеренно не стартует в production-режиме, потому что `MemoryStorage` теряет FSM-состояния при перезапуске.

Файл `sender.session` содержит Telegram-сессию MTProto-аккаунта. Его нельзя коммитить или передавать третьим лицам.

## Запуск

Локально:

```powershell
python main.py
```

Через Docker Compose:

```powershell
docker compose up -d --build
```

Compose запускает бота с Redis и volume для SQLite-базы. Для одного инстанса это нормальная production-конфигурация. Для очень большой нагрузки планируй миграцию с SQLite на PostgreSQL.

## Проверки

```powershell
python -m pytest
python -m ruff check .
python -m compileall .
```

Форматирование:

```powershell
python -m ruff format .
```

## Статусы заказов

- `pending` - заказ создан, оплата не подтверждена.
- `payment_claimed` - пользователь нажал "Я оплатил" для CLICK, нужна ручная проверка.
- `paid` - оплата подтверждена, выдача в процессе.
- `delivery_failed` - оплата подтверждена, автовыдача не прошла, нужна ручная выдача.
- `delivered` - товар выдан.

Ручная команда `/done_<order_id>` не выдает неоплаченные `pending`-заказы. Она работает только для `payment_claimed`, `paid` и `delivery_failed`.

## Production Notes

- `.env`, базы, session-файлы и кэши исключены через `.gitignore` и `.dockerignore`.
- Конфиг валидируется на старте: бот не запускается без `BOT_TOKEN`, `ADMIN_IDS`, `TG_PAY_TOKEN`.
- SQLite включается с WAL, `busy_timeout`, `foreign_keys` и индексами для заказов, платежей и рефералок.
- Telegram checkout проверяет владельца заказа, статус, валюту, сумму и доступность промокода.
- Повторный `successful_payment` не приводит к повторной выдаче и повторной рефералке.
- Промокод списывается при подтверждении оплаты, а не при создании инвойса.
- Для FSM в production используется Redis через `REDIS_URL`.

## Тесты

Тесты покрывают:

- успешную оплату и автовыдачу;
- повторную обработку `successful_payment`;
- отказ при неверной сумме платежа;
- запрет ручной выдачи неоплаченного заказа;
- провал автовыдачи и ручную команду `/done_<order_id>`;
- промокоды, лимит использований и привязку к товару;
- CLICK-заявку без дублей уведомления;
- реферальное начисление без повторного начисления;
- runtime-валидацию обязательного конфига.
