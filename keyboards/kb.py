from aiogram.types import (
    InlineKeyboardMarkup, InlineKeyboardButton as Btn,
    ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove,
)
from catalog import STARS_POPULAR, STARS_ALL, PREMIUM_PRODUCTS, PRODUCTS, GATEWAYS
from config import config
from i18n import t


# ── Геолокация при старте ─────────────────────────────────────────────────────
def kb_request_location(lang: str) -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📍  " + t("btn_location", lang), request_location=True)],
            [KeyboardButton(text="⏭  " + t("btn_skip", lang))],
        ],
        resize_keyboard=True,
        one_time_keyboard=True,
    )

def kb_remove() -> ReplyKeyboardRemove:
    return ReplyKeyboardRemove()


# ── Главное меню ──────────────────────────────────────────────────────────────
def kb_main(lang: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [Btn(text=t("btn_stars",   lang), callback_data="cat:stars")],
        [Btn(text=t("btn_premium", lang), callback_data="cat:premium")],
        [Btn(text=t("btn_orders",  lang), callback_data="my_orders"),
         Btn(text=t("btn_ref",     lang), callback_data="referral")],
        [Btn(text=t("btn_support", lang), callback_data="support")],
    ])


# ── Звёзды — популярные ───────────────────────────────────────────────────────
def kb_stars_popular(lang: str, prices: dict) -> InlineKeyboardMarkup:
    rows = []
    for key, p in STARS_POPULAR.items():
        price_str = prices.get(key, f"${p['price_usd']}")
        save = f"  {p['save']}" if p.get("save") else ""
        rows.append([Btn(
            text=f"{p['label']}  —  {price_str}{save}",
            callback_data=f"product:{key}"
        )])
    rows.append([Btn(text=t("btn_show_all", lang), callback_data="cat:stars_all")])
    rows.append([Btn(text=t("btn_back",     lang), callback_data="main")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


# ── Звёзды — все ──────────────────────────────────────────────────────────────
def kb_stars_all(lang: str, prices: dict) -> InlineKeyboardMarkup:
    rows = []
    for key, p in STARS_ALL.items():
        price_str = prices.get(key, f"${p['price_usd']}")
        badge = " 🔥" if p.get("popular") else ""
        save = f"  {p['save']}" if p.get("save") else ""
        rows.append([Btn(
            text=f"{p['label']}{badge}  —  {price_str}{save}",
            callback_data=f"product:{key}"
        )])
    rows.append([Btn(text=t("btn_back", lang), callback_data="cat:stars")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


# ── Premium ───────────────────────────────────────────────────────────────────
def kb_premium(lang: str, prices: dict) -> InlineKeyboardMarkup:
    rows = []
    for key, p in PREMIUM_PRODUCTS.items():
        price_str = prices.get(key, f"${p['price_usd']}")
        save = f"  {p['save']}" if p.get("save") else ""
        rows.append([Btn(
            text=f"{p['label']}  —  {price_str}{save}",
            callback_data=f"product:{key}"
        )])
    rows.append([Btn(text=t("btn_back", lang), callback_data="main")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


# ── Карточка товара ───────────────────────────────────────────────────────────
def kb_product(lang: str, product_key: str) -> InlineKeyboardMarkup:
    p = PRODUCTS[product_key]
    back = "cat:stars" if p["type"] == "stars" else "cat:premium"
    return InlineKeyboardMarkup(inline_keyboard=[
        [Btn(text=t("btn_promo",   lang), callback_data=f"promo:{product_key}")],
        [Btn(text=t("btn_payment", lang), callback_data=f"gateways:{product_key}")],
        [Btn(text=t("btn_back",    lang), callback_data=back)],
    ])


# ── Шлюзы — с CLICK только для UZ ────────────────────────────────────────────
def kb_gateways(lang: str, product_key: str, country: str = "") -> InlineKeyboardMarkup:
    rows = []
    gateways_to_show = ["telegram"]
    if country == "UZ":
        gateways_to_show.append("click")
    for gw_id in gateways_to_show:
        gw = GATEWAYS.get(gw_id)
        if gw:
            rows.append([Btn(text=gw["label"], callback_data=f"pay:{product_key}:{gw_id}")])
    rows.append([Btn(text=t("btn_back", lang), callback_data=f"product:{product_key}")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


# ── Ссылка на оплату ──────────────────────────────────────────────────────────
def kb_pay_link(lang: str, url: str, order_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [Btn(text=t("btn_pay_link", lang), url=url)],
        [Btn(text=t("btn_paid",     lang), callback_data=f"check:{order_id}")],
        [Btn(text=t("btn_cancel",   lang), callback_data="main")],
    ])


# ── После оплаты ──────────────────────────────────────────────────────────────
def kb_after_payment(lang: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [Btn(text=t("btn_buy_more", lang), callback_data="main")],
        [Btn(text=t("btn_orders",   lang), callback_data="my_orders")],
    ])


# ── Назад ─────────────────────────────────────────────────────────────────────
def kb_back_main(lang: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [Btn(text=t("btn_main", lang), callback_data="main")]
    ])


# ── Поддержка ─────────────────────────────────────────────────────────────────
def kb_support(lang: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [Btn(text=t("btn_support_link", lang),
             url=f"https://t.me/{config.SUPPORT_USERNAME}")],
        [Btn(text=t("btn_back", lang), callback_data="main")],
    ])


# ── Промокод ─────────────────────────────────────────────────────────────────
def kb_promo_cancel(lang: str, product_key: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [Btn(text=t("btn_skip_promo", lang), callback_data=f"gateways:{product_key}")],
        [Btn(text=t("btn_back",       lang), callback_data=f"product:{product_key}")],
    ])
