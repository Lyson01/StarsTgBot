import asyncio

import handlers.handlers as handlers
from catalog import PRODUCTS
from database.db import (
    create_order,
    get_order,
    get_ref_stats,
    upsert_user,
)
from tests.conftest import FakeBot, FakeMessage, successful_payment


def test_successful_payment_delivers_and_is_idempotent(monkeypatch):
    referrer_id = 100
    buyer_id = 200
    product = PRODUCTS["stars_100"]

    upsert_user(referrer_id, "ref", "Referrer", "en", "USD", "$")
    upsert_user(buyer_id, "buyer", "Buyer", "en", "USD", "$", ref_by=referrer_id)
    order_id = create_order(
        buyer_id,
        "stars_100",
        product["label"],
        10.00,
        "$10.00",
        "telegram",
    )

    delivery_calls = []

    async def fake_deliver(bot, user_id, product, order_id, order, user_row):
        delivery_calls.append(order_id)
        return True

    monkeypatch.setattr(handlers, "deliver", fake_deliver)

    bot = FakeBot()
    msg = FakeMessage(
        buyer_id,
        first_name="<b>Alice</b>",
        payment=successful_payment(order_id, 1000),
    )

    asyncio.run(handlers.successful_payment(msg, bot))
    asyncio.run(handlers.successful_payment(msg, bot))

    assert get_order(order_id)["status"] == "delivered"
    assert delivery_calls == [order_id]
    assert get_ref_stats(referrer_id) == {"count": 1, "earned": 0.5}
    assert len([m for m in bot.messages if m["chat_id"] == referrer_id]) == 1
    assert "&lt;b&gt;Alice&lt;/b&gt;" in bot.messages[0]["text"]


def test_successful_payment_rejects_amount_mismatch(monkeypatch):
    buyer_id = 201
    product = PRODUCTS["stars_100"]
    upsert_user(buyer_id, "buyer", "Buyer", "en", "USD", "$")
    order_id = create_order(
        buyer_id,
        "stars_100",
        product["label"],
        10.00,
        "$10.00",
        "telegram",
    )

    async def fake_deliver(*args, **kwargs):
        raise AssertionError("delivery should not run for mismatched payments")

    monkeypatch.setattr(handlers, "deliver", fake_deliver)

    msg = FakeMessage(buyer_id, payment=successful_payment(order_id, 999))

    asyncio.run(handlers.successful_payment(msg, FakeBot()))

    assert get_order(order_id)["status"] == "pending"


def test_failed_auto_delivery_can_be_completed_manually(monkeypatch):
    buyer_id = 202
    admin_id = 9001
    product = PRODUCTS["stars_100"]
    upsert_user(buyer_id, "buyer", "Buyer", "en", "USD", "$")
    order_id = create_order(
        buyer_id,
        "stars_100",
        product["label"],
        10.00,
        "$10.00",
        "telegram",
    )

    async def fake_deliver(*args, **kwargs):
        return False

    monkeypatch.setattr(handlers, "deliver", fake_deliver)

    bot = FakeBot()
    msg = FakeMessage(buyer_id, payment=successful_payment(order_id, 1000))
    asyncio.run(handlers.successful_payment(msg, bot))

    assert get_order(order_id)["status"] == "delivery_failed"

    admin_msg = FakeMessage(admin_id, text=f"/done_{order_id}")
    asyncio.run(handlers.cmd_done(admin_msg, bot))

    assert get_order(order_id)["status"] == "delivered"
    assert any(m["chat_id"] == buyer_id for m in bot.messages)


def test_manual_done_does_not_deliver_unpaid_pending_order():
    buyer_id = 203
    admin_id = 9001
    product = PRODUCTS["stars_100"]
    upsert_user(buyer_id, "buyer", "Buyer", "en", "USD", "$")
    order_id = create_order(
        buyer_id,
        "stars_100",
        product["label"],
        10.00,
        "$10.00",
        "telegram",
    )

    bot = FakeBot()
    admin_msg = FakeMessage(admin_id, text=f"/done_{order_id}")
    asyncio.run(handlers.cmd_done(admin_msg, bot))

    assert get_order(order_id)["status"] == "pending"
    assert bot.messages == []
