"""
sender/stars_sender.py
Автоматическая отправка Telegram Stars через MTProto аккаунт.

Как работает:
  1. У тебя есть второй Telegram аккаунт с балансом Stars (купленных на Fragment)
  2. Этот модуль логинится в тот аккаунт через Pyrogram
  3. После оплаты заказа — бот автоматически отправляет Stars покупателю

Настройка:
  1. Зайди на https://my.telegram.org → API development tools
  2. Создай приложение → получи API_ID и API_HASH
  3. Впиши их в .env
  4. При первом запуске введи номер телефона и код из SMS
  5. Сессия сохранится в файл sender.session — больше не нужно входить
"""

import asyncio
import logging
from typing import Optional

log = logging.getLogger(__name__)

try:
    from pyrogram import Client
    from pyrogram.errors import (
        FloodWait, PeerIdInvalid,
        InputUserDeactivated, UserIsBlocked,
    )
    from pyrogram.raw import functions, types as raw_types
    PYROGRAM_AVAILABLE = True
except ImportError:
    PYROGRAM_AVAILABLE = False
    log.warning("Pyrogram не установлен. Автовыдача Stars недоступна.")

from config import config


class StarsSender:
    """
    Клиент для автоматической отправки Stars.
    Использует MTProto аккаунт (не бот).
    """

    def __init__(self):
        self._client: Optional["Client"] = None
        self._ready = False

    async def start(self):
        """Запускает Pyrogram клиент. Вызывать при старте бота."""
        if not PYROGRAM_AVAILABLE:
            log.warning("⚠️ Pyrogram не установлен — автовыдача отключена.")
            return
        if not config.SENDER_API_ID or not config.SENDER_API_HASH:
            log.warning("⚠️ SENDER_API_ID / SENDER_API_HASH не заданы — автовыдача отключена.")
            return

        self._client = Client(
            name="sender",               # имя файла сессии: sender.session
            api_id=config.SENDER_API_ID,
            api_hash=config.SENDER_API_HASH,
            phone_number=config.SENDER_PHONE,
            workdir=".",                  # сессия хранится рядом с main.py
        )
        try:
            await self._client.start()
            me = await self._client.get_me()
            self._ready = True
            log.info(f"✅ Stars sender запущен как @{me.username} (id={me.id})")
        except Exception as e:
            log.error(f"❌ Не удалось запустить Stars sender: {e}")
            self._ready = False

    async def stop(self):
        """Останавливает клиент при завершении бота."""
        if self._client and self._ready:
            await self._client.stop()
            log.info("Stars sender остановлен.")

    @property
    def is_ready(self) -> bool:
        return PYROGRAM_AVAILABLE and self._ready and self._client is not None

    async def get_balance(self) -> Optional[int]:
        """Возвращает текущий баланс Stars на аккаунте-отправителе."""
        if not self.is_ready:
            return None
        try:
            result = await self._client.invoke(
                functions.payments.GetStarsBalance(peer=raw_types.InputPeerSelf())
            )
            return result.balance.amount
        except Exception as e:
            log.error(f"Ошибка получения баланса Stars: {e}")
            return None

    async def send_stars(self, user_id: int, amount: int) -> dict:
        """
        Отправляет Stars пользователю.

        Args:
            user_id: Telegram ID получателя
            amount:  Количество Stars

        Returns:
            {"ok": True}  — успешно
            {"ok": False, "error": "текст ошибки"}  — ошибка
        """
        if not self.is_ready:
            return {"ok": False, "error": "Sender не запущен"}

        # Проверяем баланс перед отправкой
        balance = await self.get_balance()
        if balance is not None and balance < amount:
            return {
                "ok": False,
                "error": f"Недостаточно Stars. Баланс: {balance}, нужно: {amount}"
            }

        try:
            # Получаем InputPeer пользователя
            peer = await self._client.resolve_peer(user_id)

            # Отправляем Stars через MTProto
            await self._client.invoke(
                functions.payments.SendStarsForm(
                    form_id=0,
                    peer=peer,
                    stars=raw_types.InputStarsTransaction(
                        stars=amount,
                        peer=peer,
                    )
                )
            )
            log.info(f"✅ Отправлено {amount} Stars → user {user_id}")
            return {"ok": True}

        except FloodWait as e:
            log.warning(f"FloodWait {e.value}s при отправке Stars")
            await asyncio.sleep(e.value)
            return await self.send_stars(user_id, amount)  # retry

        except (PeerIdInvalid, InputUserDeactivated):
            return {"ok": False, "error": "Пользователь не найден или удалён"}

        except UserIsBlocked:
            return {"ok": False, "error": "Пользователь заблокировал аккаунт-отправитель"}

        except Exception as e:
            log.error(f"Ошибка отправки Stars: {e}")
            return {"ok": False, "error": str(e)}

    async def send_stars_with_retry(self, user_id: int, amount: int,
                                     retries: int = 3) -> dict:
        """Отправляет Stars с повторными попытками."""
        for attempt in range(1, retries + 1):
            result = await self.send_stars(user_id, amount)
            if result["ok"]:
                return result
            log.warning(f"Попытка {attempt}/{retries} не удалась: {result['error']}")
            if attempt < retries:
                await asyncio.sleep(2 * attempt)
        return {"ok": False, "error": f"Все {retries} попытки не удались"}


# Глобальный экземпляр — создаётся один раз при старте
stars_sender = StarsSender()
