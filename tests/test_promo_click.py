import asyncio

import handlers.handlers as handlers
from catalog import PRODUCTS
from database.db import (
    create_order,
    create_promo,
    get_order,
    get_promo,
    use_promo,
    upsert_user,
)
from tests.conftest import (
    FakeBot,
    FakeCallback,
    FakeMessage,
    FakePreCheckout,
    FakeState,
    successful_payment,
)


def test_pre_checkout_validates_order_user_and_amount():
    user_id = 300
    product = PRODUCTS["stars_100"]
    upsert_user(user_id, "buyer", "Buyer", "en", "USD", "$")
    order_id = create_order(
        user_id,
        "stars_100",
        product["label"],
        0.51,
        "$0.51",
        "telegram",
    )

    ok_query = FakePreCheckout(user_id, str(order_id), 51)
    asyncio.run(handlers.pre_checkout(ok_query))
    assert ok_query.answers == [{"ok": True}]

    bad_query = FakePreCheckout(user_id, str(order_id), 50)
    asyncio.run(handlers.pre_checkout(bad_query))
    assert bad_query.answers[0]["ok"] is False


def test_pre_checkout_rejects_expired_promo():
    user_id = 303
    product = PRODUCTS["stars_100"]
    upsert_user(user_id, "buyer", "Buyer", "en", "USD", "$")
    create_promo("SALE1", 50, max_uses=1)
    assert use_promo("SALE1") is True
    order_id = create_order(
        user_id,
        "stars_100",
        product["label"],
        0.26,
        "$0.26",
        "telegram",
        promo_code="SALE1",
        discount_pct=50,
    )

    query = FakePreCheckout(user_id, str(order_id), 26)
    asyncio.run(handlers.pre_checkout(query))

    assert query.answers[0]["ok"] is False
    assert "Promo" in query.answers[0]["error_message"]


def test_promo_is_redeemed_on_payment_and_bound_to_product(monkeypatch):
    user_id = 301
    product = PRODUCTS["stars_100"]
    upsert_user(user_id, "buyer", "Buyer", "en", "USD", "$")
    create_promo("SALE50", 50, max_uses=1)

    invoices = []

    async def fake_send_invoice(bot, chat_id, order_id, label, price_usd):
        invoices.append({"order_id": order_id, "price_usd": price_usd})

    monkeypatch.setattr(handlers.telegram_pay, "send_invoice", fake_send_invoice)

    state = FakeState(
        {"promo_code": "SALE50", "discount": 50.0, "promo_product_key": "stars_100"}
    )
    cb = FakeCallback(user_id, "pay:stars_100:telegram")
    asyncio.run(handlers.cb_pay(cb, FakeBot(), state))

    first_order = get_order(invoices[-1]["order_id"])
    assert first_order["promo_code"] == "SALE50"
    assert first_order["price_usd"] == 0.26
    assert get_promo("SALE50") is not None

    async def fake_deliver(*args, **kwargs):
        return True

    monkeypatch.setattr(handlers, "deliver", fake_deliver)
    msg = FakeMessage(user_id, payment=successful_payment(first_order["id"], 26))
    asyncio.run(handlers.successful_payment(msg, FakeBot()))

    assert get_promo("SALE50") is None

    stale_state = FakeState(
        {"promo_code": "SALE50", "discount": 50.0, "promo_product_key": "stars_100"}
    )
    cb = FakeCallback(user_id, "pay:stars_100:telegram")
    asyncio.run(handlers.cb_pay(cb, FakeBot(), stale_state))

    second_order = get_order(invoices[-1]["order_id"])
    assert second_order["promo_code"] is None
    assert second_order["price_usd"] == product["price_usd"]

    wrong_product_state = FakeState(
        {"promo_code": "SALE50", "discount": 50.0, "promo_product_key": "stars_100"}
    )
    cb = FakeCallback(user_id, "pay:prem_1m:telegram")
    asyncio.run(handlers.cb_pay(cb, FakeBot(), wrong_product_state))

    third_order = get_order(invoices[-1]["order_id"])
    assert third_order["product_key"] == "prem_1m"
    assert third_order["promo_code"] is None
    assert third_order["price_usd"] == PRODUCTS["prem_1m"]["price_usd"]


def test_click_claim_marks_order_once_and_notifies_admin_once(monkeypatch):
    user_id = 302
    product = PRODUCTS["stars_100"]
    upsert_user(user_id, "buyer", "Buyer", "en", "USD", "$", country="UZ")
    order_id = create_order(
        user_id,
        "stars_100",
        product["label"],
        0.51,
        "6,500 sum",
        "click",
    )

    async def fake_check_payment(order_id):
        return False

    monkeypatch.setattr(handlers.click_pay, "check_payment", fake_check_payment)

    bot = FakeBot()
    cb = FakeCallback(user_id, f"check:{order_id}")
    asyncio.run(handlers.cb_check(cb, bot))

    assert get_order(order_id)["status"] == "payment_claimed"
    assert len(bot.messages) == 1
    assert bot.messages[0]["chat_id"] == 9001

    cb = FakeCallback(user_id, f"check:{order_id}")
    asyncio.run(handlers.cb_check(cb, bot))

    assert get_order(order_id)["status"] == "payment_claimed"
    assert len(bot.messages) == 1
