"""
delivery.py — выдача товара после оплаты.
Автоматически отправляет Stars/Premium через MTProto аккаунт.
Если автовыдача недоступна — уведомляет админа для ручной выдачи.
"""
import logging
from aiogram import Bot
from config import config
from i18n import t

log = logging.getLogger(__name__)


async def deliver(bot: Bot, user_id: int, product: dict,
                  order_id: int, order, user_row):
    lang        = (user_row["lang"]      if user_row else None) or "en"
    country     = (user_row["country"]   if user_row else None) or ""
    price_local = (order["price_local"]  if order    else None) or ""
    promo       = (order["promo_code"]   if order    else None) or ""
    discount    = (order["discount_pct"] if order    else 0)
    promo_line  = f"\n🎟 Промокод: {promo} (−{discount}%)" if promo else ""

    product_type = product["type"]
    amount       = product["amount"]

    auto_ok    = False
    auto_error = ""

    # ── Попытка автовыдачи ────────────────────────────────────────────────────
    try:
        from sender.stars_sender import stars_sender
        from sender.premium_sender import send_premium

        if product_type == "stars" and stars_sender.is_ready:
            log.info(f"Автовыдача {amount} Stars → user {user_id}")
            result = await stars_sender.send_stars_with_retry(user_id, amount)
            auto_ok    = result["ok"]
            auto_error = result.get("error", "")

            if auto_ok:
                balance = await stars_sender.get_balance()
                if balance is not None and balance < config.STARS_LOW_BALANCE:
                    await _notify_admins(
                        bot,
                        f"⚠️ <b>Низкий баланс Stars!</b>\n"
                        f"Остаток: <b>{balance} Stars</b>\n"
                        f"Пополни баланс на Fragment.",
                    )

        elif product_type == "premium" and stars_sender.is_ready:
            log.info(f"Автовыдача Premium {amount} мес. → user {user_id}")
            result = await send_premium(user_id, amount)
            auto_ok    = result["ok"]
            auto_error = result.get("error", "")

    except Exception as e:
        auto_ok    = False
        auto_error = str(e)
        log.error(f"Ошибка автовыдачи заказ #{order_id}: {e}")

    # ── Уведомление админов ───────────────────────────────────────────────────
    if auto_ok:
        await _notify_admins(
            bot,
            f"✅ <b>Автовыдача #{order_id}</b>\n"
            f"👤 <code>{user_id}</code>\n"
            f"📦 <b>{product['label']}</b>\n"
            f"💵 ${order['price_usd']} ({price_local})"
            f"{promo_line}\n🌍 {country}",
        )
    else:
        error_line = f"\n⚠️ Причина: {auto_error}" if auto_error else ""
        await _notify_admins(
            bot,
            f"🆕 <b>Заказ #{order_id} — нужна ручная выдача!</b>\n"
            f"👤 <code>{user_id}</code>\n"
            f"📦 <b>{product['label']}</b>\n"
            f"💵 ${order['price_usd']} ({price_local})"
            f"{promo_line}\n🌍 {country}"
            f"{error_line}\n\n"
            f"После выдачи: /done_{order_id}",
        )

    # ── Уведомление пользователя ──────────────────────────────────────────────
    msg_key = "delivery_auto" if auto_ok else "delivery_msg"
    await bot.send_message(
        user_id,
        t(msg_key, lang, label=product["label"], order_id=order_id),
        parse_mode="HTML",
    )
    return auto_ok


async def _notify_admins(bot: Bot, text: str):
    for admin_id in config.ADMIN_IDS:
        try:
            await bot.send_message(admin_id, text, parse_mode="HTML")
        except Exception:
            pass
