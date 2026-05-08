from types import SimpleNamespace

import pytest

from config import config
from database.db import init_db


@pytest.fixture(autouse=True)
def isolated_config(tmp_path):
    config.DB_PATH = str(tmp_path / "test.db")
    config.ENV = "development"
    config.REDIS_URL = ""
    config.REQUIRE_REDIS = False
    config.ADMIN_IDS = [9001]
    config.LOG_CHANNEL_ID = 0
    config.BOT_TOKEN = "123:test"
    config.TG_PAY_TOKEN = "pay:test"
    config.REF_PERCENT = 5
    config.MAX_ORDERS_PER_HOUR = 10
    init_db()


class FakeBot:
    def __init__(self):
        self.messages = []

    async def send_message(self, chat_id, text, **kwargs):
        message = FakeSentMessage(text)
        self.messages.append({"chat_id": chat_id, "text": text, "kwargs": kwargs})
        return message


class FakeSentMessage:
    def __init__(self, text=""):
        self.text = text
        self.edits = []

    async def edit_text(self, text, **kwargs):
        self.text = text
        self.edits.append({"text": text, "kwargs": kwargs})


class FakeMessage:
    def __init__(self, user_id, text="", first_name="Buyer", payment=None):
        self.from_user = SimpleNamespace(id=user_id, first_name=first_name)
        self.text = text
        self.successful_payment = payment
        self.answers = []

    async def answer(self, text, **kwargs):
        self.answers.append({"text": text, "kwargs": kwargs})
        return FakeSentMessage(text)


class FakeCallback:
    def __init__(self, user_id, data):
        self.from_user = SimpleNamespace(id=user_id, first_name="Buyer")
        self.data = data
        self.message = FakeSentMessage()
        self.answers = []

    async def answer(self, text=None, **kwargs):
        self.answers.append({"text": text, "kwargs": kwargs})


class FakeState:
    def __init__(self, data=None):
        self.data = dict(data or {})
        self.state = None
        self.was_cleared = False

    async def get_data(self):
        return dict(self.data)

    async def update_data(self, **kwargs):
        self.data.update(kwargs)

    async def set_state(self, state):
        self.state = state

    async def clear(self):
        self.data.clear()
        self.state = None
        self.was_cleared = True


class FakePreCheckout:
    def __init__(self, user_id, payload, total_amount, currency="USD"):
        self.from_user = SimpleNamespace(id=user_id)
        self.invoice_payload = payload
        self.total_amount = total_amount
        self.currency = currency
        self.answers = []

    async def answer(self, **kwargs):
        self.answers.append(kwargs)


def successful_payment(payload, total_amount, currency="USD"):
    return SimpleNamespace(
        invoice_payload=str(payload),
        total_amount=total_amount,
        currency=currency,
    )
