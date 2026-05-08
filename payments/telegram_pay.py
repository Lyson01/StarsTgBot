from aiogram import Bot
from aiogram.types import LabeledPrice
from config import config

async def send_invoice(bot: Bot, chat_id: int, order_id: int, label: str, price_usd: float):
    await bot.send_invoice(
        chat_id=chat_id,
        title=label,
        description=label,
        payload=str(order_id),
        provider_token=config.TG_PAY_TOKEN,
        currency="USD",
        prices=[LabeledPrice(label=label, amount=int(price_usd * 100))],
        start_parameter=f"order_{order_id}",
    )
