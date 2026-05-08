"""
sender/premium_sender.py
Автоматическая отправка Telegram Premium через MTProto аккаунт.

Telegram Premium можно подарить другому пользователю через:
  payments.giveawayInfo / payments.sendPremiumForm

Для этого аккаунт-отправитель должен иметь активный Premium.
"""

import asyncio
import logging

log = logging.getLogger(__name__)

try:
    from pyrogram.errors import FloodWait, PeerIdInvalid
    from pyrogram.raw import functions
    PYROGRAM_AVAILABLE = True
except ImportError:
    PYROGRAM_AVAILABLE = False

from sender.stars_sender import stars_sender  # используем тот же клиент


# Соответствие месяцев → Telegram subscription period
MONTHS_TO_PERIOD = {
    1:  1,
    3:  3,
    6:  6,
    12: 12,
}


async def send_premium(user_id: int, months: int) -> dict:
    """
    Дарит Telegram Premium пользователю.

    Args:
        user_id: Telegram ID получателя
        months:  Срок подписки в месяцах (1, 3, 6, 12)

    Returns:
        {"ok": True} или {"ok": False, "error": "..."}
    """
    if not stars_sender.is_ready:
        return {"ok": False, "error": "Sender не запущен"}

    client = stars_sender._client
    period = MONTHS_TO_PERIOD.get(months, 1)

    try:
        peer = await client.resolve_peer(user_id)

        # Получаем форму для подарка Premium
        form = await client.invoke(
            functions.payments.GetPremiumGiftCodeOptions(
                peer=peer
            )
        )

        # Ищем нужный период
        option = None
        for opt in form:
            if hasattr(opt, "months") and opt.months == period:
                option = opt
                break

        if not option:
            return {"ok": False, "error": f"Период {months} мес. недоступен"}

        # Отправляем подарок
        await client.invoke(
            functions.payments.SendPremiumForm(
                form_id=option.id if hasattr(option, "id") else 0,
                peer=peer,
            )
        )

        log.info(f"✅ Отправлен Premium {months} мес. → user {user_id}")
        return {"ok": True}

    except FloodWait as e:
        await asyncio.sleep(e.value)
        return await send_premium(user_id, months)

    except PeerIdInvalid:
        return {"ok": False, "error": "Пользователь не найден"}

    except Exception as e:
        log.error(f"Ошибка отправки Premium: {e}")
        return {"ok": False, "error": str(e)}
