"""
handlers.py — все хэндлеры.
Фичи: геолокация + кнопка «Пропустить», CLICK для UZ,
реферальная система, промокоды, антифрод, админ-панель.
"""
import asyncio
import html
from types import SimpleNamespace
from aiogram import Router, F, Bot
from aiogram.types import Message, CallbackQuery, PreCheckoutQuery
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from catalog import PRODUCTS, STARS_POPULAR, STARS_ALL, PREMIUM_PRODUCTS
from config import config
from database.db import (
    upsert_user, get_user, update_user_locale,
    create_order, set_payment_id,
    mark_paid_if_payable, mark_payment_claimed,
    mark_delivered, mark_delivery_failed,
    get_order, get_user_orders, count_recent_orders,
    get_stats, get_all_user_ids,
    get_promo, create_promo,
    add_ref_earning, get_ref_stats,
)
from keyboards.kb import (
    kb_request_location, kb_remove, kb_main,
    kb_stars_popular, kb_stars_all, kb_premium,
    kb_product, kb_gateways, kb_pay_link,
    kb_after_payment, kb_back_main, kb_support,
    kb_promo_cancel,
)
from i18n import t
from currency import format_price, convert
from geo import coords_to_country
from countries import get_data_by_country, get_data_by_lang
from delivery import deliver
from payments import telegram_pay, click_pay

router = Router()

PAID_ORDER_STATUSES = {"paid", "delivery_failed", "delivered"}
PAYABLE_ORDER_STATUSES = {"pending", "payment_claimed"}


# ── FSM состояния ─────────────────────────────────────────────────────────────
class PromoState(StatesGroup):
    waiting = State()


# ── Хелперы ───────────────────────────────────────────────────────────────────
def _lang(row) -> str:
    return (row["lang"] if row else None) or "en"

def _cur(row) -> tuple:
    if row:
        return row["currency"] or "USD", row["symbol"] or "$"
    return "USD", "$"

def _country(row) -> str:
    return (row["country"] if row else None) or ""

async def _prices(products: dict, currency: str, symbol: str) -> dict:
    return {k: await format_price(p["price_usd"], currency, symbol)
            for k, p in products.items()}

async def _log_error(bot: Bot, text: str):
    if config.LOG_CHANNEL_ID:
        try:
            await bot.send_message(config.LOG_CHANNEL_ID, f"⚠️ {text}")
        except Exception:
            pass

def _expected_payment_amount(price_usd: float) -> int:
    return int(round(price_usd * 100))

def _is_payment_amount_valid(payment, order) -> bool:
    return (
        getattr(payment, "currency", "") == "USD"
        and getattr(payment, "total_amount", None) == _expected_payment_amount(order["price_usd"])
    )

async def _finalize_delivery(bot: Bot, user_id: int, order_id: int, order, row) -> bool:
    p = PRODUCTS[order["product_key"]]
    try:
        auto_ok = await deliver(bot, user_id, p, order_id, order, row)
    except Exception as e:
        await _log_error(bot, f"Delivery error order#{order_id}: {e}")
        auto_ok = False

    if auto_ok:
        mark_delivered(order_id)
    else:
        mark_delivery_failed(order_id)
    return auto_ok

async def _add_referral_earning(bot: Bot, buyer, order, row):
    if not row or not row["ref_by"]:
        return

    earning = round(order["price_usd"] * config.REF_PERCENT / 100, 4)
    if not add_ref_earning(row["ref_by"], buyer.id, order["id"], earning):
        return

    try:
        ref_row = get_user(row["ref_by"])
        ref_lang = _lang(ref_row)
        buyer_name = html.escape(buyer.first_name or "")
        await bot.send_message(
            row["ref_by"],
            t("ref_earned", ref_lang, amount=earning, name=buyer_name),
            parse_mode="HTML",
        )
    except Exception:
        pass


# ── /start ────────────────────────────────────────────────────────────────────
@router.message(CommandStart())
async def cmd_start(msg: Message):
    u = msg.from_user
    args = msg.text.split()
    ref_by = None
    if len(args) > 1 and args[1].startswith("ref"):
        try:
            ref_by = int(args[1][3:])
            if ref_by == u.id:
                ref_by = None
        except ValueError:
            ref_by = None

    lc = (u.language_code or "en").lower().split("-")[0]
    lang, currency, symbol = get_data_by_lang(lc)
    upsert_user(u.id, u.username or "", u.full_name,
                lang, currency, symbol, ref_by=ref_by)
    await msg.answer(
        t("location_request", lang),
        reply_markup=kb_request_location(lang),
    )


# ── Получение геолокации ──────────────────────────────────────────────────────
@router.message(F.location)
async def got_location(msg: Message):
    user_row = get_user(msg.from_user.id)
    lat, lon = msg.location.latitude, msg.location.longitude
    country_code = await coords_to_country(lat, lon)
    if country_code:
        lang, currency, symbol = get_data_by_country(country_code)
    else:
        lang, currency, symbol = _lang(user_row), *_cur(user_row)
        country_code = ""
    update_user_locale(msg.from_user.id, lang, currency, symbol, country_code, lat, lon)
    await msg.answer("✓", reply_markup=kb_remove())
    await msg.answer(
        t("welcome", lang), reply_markup=kb_main(lang), parse_mode="HTML"
    )


# ── Кнопка «Пропустить» ───────────────────────────────────────────────────────
@router.message(F.text.startswith("⏭"))
async def skip_location(msg: Message):
    user_row = get_user(msg.from_user.id)
    lang = _lang(user_row)
    await msg.answer("✓", reply_markup=kb_remove())
    await msg.answer(
        t("welcome", lang), reply_markup=kb_main(lang), parse_mode="HTML"
    )


# ── Главное меню ──────────────────────────────────────────────────────────────
@router.callback_query(F.data == "main")
async def cb_main(cb: CallbackQuery):
    row = get_user(cb.from_user.id)
    lang = _lang(row)
    await cb.message.edit_text(
        t("choose_product", lang), reply_markup=kb_main(lang), parse_mode="HTML"
    )


# ── Stars — популярные ────────────────────────────────────────────────────────
@router.callback_query(F.data == "cat:stars")
async def cb_cat_stars(cb: CallbackQuery):
    row = get_user(cb.from_user.id)
    lang = _lang(row)
    currency, symbol = _cur(row)
    prices = await _prices(STARS_POPULAR, currency, symbol)
    await cb.message.edit_text(
        f"{t('stars_title',lang)}\n\n{t('stars_desc',lang)}\n\n{t('stars_popular',lang)}",
        reply_markup=kb_stars_popular(lang, prices), parse_mode="HTML"
    )


# ── Stars — все ───────────────────────────────────────────────────────────────
@router.callback_query(F.data == "cat:stars_all")
async def cb_cat_stars_all(cb: CallbackQuery):
    row = get_user(cb.from_user.id)
    lang = _lang(row)
    currency, symbol = _cur(row)
    prices = await _prices(STARS_ALL, currency, symbol)
    await cb.message.edit_text(
        f"{t('stars_all_title',lang)}\n\n{t('stars_all_desc',lang)}",
        reply_markup=kb_stars_all(lang, prices), parse_mode="HTML"
    )


# ── Premium ───────────────────────────────────────────────────────────────────
@router.callback_query(F.data == "cat:premium")
async def cb_cat_premium(cb: CallbackQuery):
    row = get_user(cb.from_user.id)
    lang = _lang(row)
    currency, symbol = _cur(row)
    prices = await _prices(PREMIUM_PRODUCTS, currency, symbol)
    await cb.message.edit_text(
        f"{t('premium_title',lang)}\n\n{t('premium_desc',lang)}\n\n{t('choose_pack',lang)}",
        reply_markup=kb_premium(lang, prices), parse_mode="HTML"
    )


# ── Карточка товара ───────────────────────────────────────────────────────────
@router.callback_query(F.data.startswith("product:"))
async def cb_product(cb: CallbackQuery):
    key = cb.data.split(":")[1]
    p = PRODUCTS[key]
    row = get_user(cb.from_user.id)
    lang = _lang(row)
    currency, symbol = _cur(row)
    price_str = await format_price(p["price_usd"], currency, symbol)
    if p["type"] == "stars":
        detail = t("product_stars", lang, amount=f"{p['amount']:,}")
    else:
        detail = t("product_premium", lang, amount=p["amount"])
    save_line = f"\n💰 {t('save_badge', lang, pct=p['save'])}" if p.get("save") else ""
    text = f"{detail}\n{t('product_price',lang,price=price_str)}{save_line}\n\n{t('choose_payment',lang)}"
    await cb.message.edit_text(text, reply_markup=kb_product(lang, key), parse_mode="HTML")


# ── Промокод — запрос ────────────────────────────────────────────────────────
@router.callback_query(F.data.startswith("promo:"))
async def cb_promo_ask(cb: CallbackQuery, state: FSMContext):
    product_key = cb.data.split(":")[1]
    row = get_user(cb.from_user.id)
    lang = _lang(row)
    await state.update_data(product_key=product_key)
    await state.set_state(PromoState.waiting)
    await cb.message.edit_text(
        t("promo_enter", lang),
        reply_markup=kb_promo_cancel(lang, product_key),
        parse_mode="HTML",
    )


# ── Промокод — обработка ─────────────────────────────────────────────────────
@router.message(PromoState.waiting)
async def cb_promo_input(msg: Message, state: FSMContext):
    data = await state.get_data()
    product_key = data.get("product_key", "")
    row = get_user(msg.from_user.id)
    lang = _lang(row)
    code = msg.text.strip().upper()
    promo = get_promo(code)
    if promo:
        await state.update_data(
            promo_code=code,
            discount=promo["discount_pct"],
            promo_product_key=product_key,
        )
        await state.set_state(None)
        p = PRODUCTS[product_key]
        currency, symbol = _cur(row)
        discounted = p["price_usd"] * (1 - promo["discount_pct"] / 100)
        price_str = await format_price(discounted, currency, symbol)
        await msg.answer(
            t("promo_ok", lang, pct=int(promo["discount_pct"]), price=price_str),
            reply_markup=kb_gateways(lang, product_key, _country(row)),
            parse_mode="HTML",
        )
    else:
        await state.clear()
        await msg.answer(
            t("promo_invalid", lang),
            reply_markup=kb_gateways(lang, product_key, _country(row)),
            parse_mode="HTML",
        )


# ── Шлюзы ─────────────────────────────────────────────────────────────────────
@router.callback_query(F.data.startswith("gateways:"))
async def cb_gateways(cb: CallbackQuery, state: FSMContext):
    key = cb.data.split(":")[1]
    p = PRODUCTS[key]
    row = get_user(cb.from_user.id)
    lang = _lang(row)
    currency, symbol = _cur(row)
    country = _country(row)
    fsm_data = await state.get_data()
    discount = (
        fsm_data.get("discount", 0)
        if fsm_data.get("promo_product_key") == key
        else 0
    )
    price_usd = p["price_usd"] * (1 - discount / 100)
    price_str = await format_price(price_usd, currency, symbol)
    key_t = "product_stars" if p["type"] == "stars" else "product_premium"
    text = (
        f"{t(key_t, lang, amount=p['amount'])}\n"
        f"{t('product_price', lang, price=price_str)}\n\n"
        f"{t('choose_payment', lang)}"
    )
    await cb.message.edit_text(
        text, reply_markup=kb_gateways(lang, key, country), parse_mode="HTML"
    )


# ── Оплата ────────────────────────────────────────────────────────────────────
@router.callback_query(F.data.startswith("pay:"))
async def cb_pay(cb: CallbackQuery, bot: Bot, state: FSMContext):
    _, product_key, gateway = cb.data.split(":")
    p = PRODUCTS[product_key]
    row = get_user(cb.from_user.id)
    lang = _lang(row)
    currency, symbol = _cur(row)
    country = _country(row)

    # Антифрод
    if count_recent_orders(cb.from_user.id) >= config.MAX_ORDERS_PER_HOUR:
        await cb.answer(t("antifrod", lang), show_alert=True)
        return

    # Промокод из FSM
    fsm_data = await state.get_data()
    promo_matches_product = fsm_data.get("promo_product_key") == product_key
    promo_code = fsm_data.get("promo_code") if promo_matches_product else None
    discount = fsm_data.get("discount", 0.0) if promo_matches_product else 0.0
    await state.clear()

    if promo_code and not get_promo(promo_code):
        promo_code = None
        discount = 0.0

    price_usd = round(p["price_usd"] * (1 - discount / 100), 2)
    price_str = await format_price(price_usd, currency, symbol)

    order_id = create_order(
        cb.from_user.id, product_key, p["label"],
        price_usd, price_str, gateway, promo_code, discount
    )
    await cb.answer(t("creating_invoice", lang))

    try:
        if gateway == "telegram":
            await telegram_pay.send_invoice(bot, cb.from_user.id, order_id, p["label"], price_usd)
            await cb.message.edit_text(
                t("invoice_sent", lang), reply_markup=kb_back_main(lang), parse_mode="HTML"
            )

        elif gateway == "click":
            # Конвертируем USD → UZS для CLICK
            uzs = await convert(price_usd, "UZS")
            url = click_pay.generate_payment_url(order_id, uzs, p["label"])
            set_payment_id(order_id, str(order_id))
            await cb.message.edit_text(
                t("pay_instruction", lang),
                reply_markup=kb_pay_link(lang, url, order_id),
                parse_mode="HTML",
            )

    except Exception as e:
        await _log_error(bot, f"Pay error order#{order_id}: {e}")
        await cb.message.edit_text(
            t("invoice_error", lang),
            reply_markup=kb_gateways(lang, product_key, country),
            parse_mode="HTML",
        )


# ── Telegram Payments ─────────────────────────────────────────────────────────
@router.pre_checkout_query()
async def pre_checkout(query: PreCheckoutQuery):
    try:
        order_id = int(query.invoice_payload)
    except (TypeError, ValueError):
        await query.answer(ok=False, error_message="Invalid order.")
        return

    order = get_order(order_id)
    if not order or order["status"] not in PAYABLE_ORDER_STATUSES:
        await query.answer(ok=False, error_message="Order is not payable.")
        return
    if order["user_id"] != query.from_user.id:
        await query.answer(ok=False, error_message="Order belongs to another user.")
        return
    if not _is_payment_amount_valid(query, order):
        await query.answer(ok=False, error_message="Payment amount mismatch.")
        return
    if order["promo_code"] and not get_promo(order["promo_code"]):
        await query.answer(ok=False, error_message="Promo code is no longer available.")
        return

    await query.answer(ok=True)

@router.message(F.successful_payment)
async def successful_payment(msg: Message, bot: Bot):
    try:
        order_id = int(msg.successful_payment.invoice_payload)
    except (TypeError, ValueError):
        return

    order = get_order(order_id)
    if not order or order["user_id"] != msg.from_user.id:
        return
    if not _is_payment_amount_valid(msg.successful_payment, order):
        return

    if not mark_paid_if_payable(order_id, msg.from_user.id):
        return

    order = get_order(order_id)
    row = get_user(msg.from_user.id)
    lang = _lang(row)
    auto_ok = await _finalize_delivery(bot, msg.from_user.id, order_id, order, row)
    await _add_referral_earning(bot, msg.from_user, order, row)
    summary_key = "order_done" if auto_ok else "payment_confirmed"
    await msg.answer(
        t(summary_key, lang, label=order["product_label"], order_id=order_id),
        reply_markup=kb_after_payment(lang), parse_mode="HTML",
    )


# ── Кнопка «Я оплатил» (для CLICK) ──────────────────────────────────────────
@router.callback_query(F.data.startswith("check:"))
async def cb_check(cb: CallbackQuery, bot: Bot):
    order_id = int(cb.data.split(":")[1])
    order = get_order(order_id)
    row = get_user(cb.from_user.id)
    lang = _lang(row)
    if not order or order["user_id"] != cb.from_user.id:
        await cb.answer(t("not_paid", lang), show_alert=True)
        return
    if order["status"] in PAID_ORDER_STATUSES:
        await cb.answer(t("already_paid", lang), show_alert=True)
        return
    if order["gateway"] != "click":
        await cb.answer(t("not_paid", lang), show_alert=True)
        return

    if await click_pay.check_payment(order_id):
        if mark_paid_if_payable(order_id, cb.from_user.id):
            order = get_order(order_id)
            await _finalize_delivery(bot, cb.from_user.id, order_id, order, row)
            await _add_referral_earning(bot, cb.from_user, order, row)
        await cb.answer(t("already_paid", lang), show_alert=True)
        return

    first_claim = mark_payment_claimed(order_id)
    if first_claim:
        for admin_id in config.ADMIN_IDS:
            try:
                await bot.send_message(
                    admin_id,
                    f"🔔 Пользователь <code>{cb.from_user.id}</code> заявил об оплате заказа #{order_id} (CLICK)\n"
                    f"Проверь и нажми /done_{order_id}",
                    parse_mode="HTML",
                )
            except Exception:
                pass
    await cb.answer(t("check_sent", lang), show_alert=True)


# ── Мои заказы ────────────────────────────────────────────────────────────────
@router.callback_query(F.data == "my_orders")
async def cb_my_orders(cb: CallbackQuery):
    row = get_user(cb.from_user.id)
    lang = _lang(row)
    orders = get_user_orders(cb.from_user.id)
    if not orders:
        await cb.message.edit_text(
            t("orders_empty", lang), reply_markup=kb_main(lang), parse_mode="HTML"
        )
        return
    icons = {
        "pending": "⏳",
        "payment_claimed": "🔎",
        "paid": "⏳",
        "delivery_failed": "🆘",
        "delivered": "✅",
        "failed": "❌",
    }
    lines = [t("orders_title", lang), ""]
    for o in orders:
        icon = icons.get(o["status"], "❓")
        local = f" ({o['price_local']})" if o["price_local"] else ""
        lines.append(f"{icon}  <b>{o['product_label']}</b>")
        lines.append(f"    ${o['price_usd']}{local} · {o['created_at'][:10]}  <code>#{o['id']}</code>")
        lines.append("")
    await cb.message.edit_text(
        "\n".join(lines), reply_markup=kb_back_main(lang), parse_mode="HTML"
    )


# ── Реферальная система ───────────────────────────────────────────────────────
@router.callback_query(F.data == "referral")
async def cb_referral(cb: CallbackQuery):
    row = get_user(cb.from_user.id)
    lang = _lang(row)
    stats = get_ref_stats(cb.from_user.id)
    bot_me = await cb.bot.get_me()
    ref_link = f"https://t.me/{bot_me.username}?start=ref{cb.from_user.id}"
    from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton as Btn
    await cb.message.edit_text(
        t("ref_info", lang,
          link=ref_link,
          count=stats["count"],
          earned=stats["earned"],
          pct=int(config.REF_PERCENT)),
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [Btn(text=t("btn_main", lang), callback_data="main")]
        ]),
        parse_mode="HTML",
    )


# ── Поддержка ─────────────────────────────────────────────────────────────────
@router.callback_query(F.data == "support")
async def cb_support(cb: CallbackQuery):
    row = get_user(cb.from_user.id)
    lang = _lang(row)
    await cb.message.edit_text(
        t("support_text", lang), reply_markup=kb_support(lang), parse_mode="HTML"
    )


# ══════════════════════════════════════════════════════════════════════════════
# АДМИН-ПАНЕЛЬ
# ══════════════════════════════════════════════════════════════════════════════

def _is_admin(user_id: int) -> bool:
    return user_id in config.ADMIN_IDS


@router.message(Command("stats"))
async def cmd_stats(msg: Message):
    if not _is_admin(msg.from_user.id):
        return
    s = get_stats()
    await msg.answer(
        f"📊 <b>Статистика</b>\n\n"
        f"👥 Пользователей: <b>{s['users']}</b>\n"
        f"🛒 Всего заказов: <b>{s['total_orders']}</b>\n\n"
        f"💰 Сегодня: <b>${s['today']}</b>\n"
        f"📅 За неделю: <b>${s['week']}</b>\n"
        f"🗓 За месяц: <b>${s['month']}</b>\n"
        f"💎 Всего: <b>${s['total_revenue']}</b>",
        parse_mode="HTML",
    )


@router.message(Command("promo"))
async def cmd_promo(msg: Message):
    """Создать промокод: /promo CODE 15 100 (код скидка% макс_использований)"""
    if not _is_admin(msg.from_user.id):
        return
    parts = msg.text.split()
    if len(parts) < 3:
        await msg.answer("Использование: /promo КОД СКИДКА% [МАКС_ИСПОЛЬЗОВАНИЙ]\nПример: /promo SALE20 20 50")
        return
    code = parts[1].upper()
    try:
        discount = float(parts[2])
        max_uses = int(parts[3]) if len(parts) > 3 else 100
    except ValueError:
        await msg.answer("Неверный формат.")
        return
    create_promo(code, discount, max_uses)
    await msg.answer(f"✅ Промокод <code>{code}</code> создан.\nСкидка: {discount}% · Использований: {max_uses}", parse_mode="HTML")


@router.message(Command("broadcast"))
async def cmd_broadcast(msg: Message, bot: Bot):
    """Рассылка: /broadcast Текст сообщения"""
    if not _is_admin(msg.from_user.id):
        return
    text = msg.text.replace("/broadcast", "", 1).strip()
    if not text:
        await msg.answer("Использование: /broadcast Текст сообщения")
        return
    user_ids = get_all_user_ids()
    sent, failed = 0, 0
    status_msg = await msg.answer(f"📤 Начинаю рассылку на {len(user_ids)} пользователей…")
    for uid in user_ids:
        try:
            await bot.send_message(uid, text, parse_mode="HTML")
            sent += 1
        except Exception:
            failed += 1
        await asyncio.sleep(0.05)  # не превышаем лимиты Telegram
    await status_msg.edit_text(
        f"✅ Рассылка завершена.\n✓ Доставлено: {sent}\n✗ Не доставлено: {failed}"
    )


@router.message(F.text.regexp(r"^/done_(\d+)$"))
async def cmd_done(msg: Message, bot: Bot):
    if not _is_admin(msg.from_user.id):
        return
    order_id = int(msg.text.split("_")[1])
    order = get_order(order_id)
    if not order:
        await msg.answer("❌ Заказ не найден.")
        return
    if order["status"] == "delivered":
        await msg.answer("ℹ️ Уже выдан.")
        return
    if not mark_delivered(order_id):
        await msg.answer("❌ Не удалось обновить статус заказа.")
        return
    row = get_user(order["user_id"])
    lang = _lang(row)
    order = get_order(order_id)
    buyer = SimpleNamespace(
        id=order["user_id"],
        first_name=(row["full_name"] if row else "") or str(order["user_id"]),
    )
    await _add_referral_earning(bot, buyer, order, row)
    await bot.send_message(
        order["user_id"],
        t("order_done", lang, label=order["product_label"], order_id=order_id),
        reply_markup=kb_after_payment(lang),
        parse_mode="HTML",
    )
    await msg.answer(f"✅ Заказ #{order_id} выдан.")
