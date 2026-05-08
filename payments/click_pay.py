"""
CLICK Uzbekistan — оплата картами Uzcard и Humo.
Документация: https://docs.click.uz
Показывается только пользователям из Узбекистана.
"""
from urllib.parse import urlencode

from config import config


def generate_payment_url(order_id: int, amount_uzs: float, description: str) -> str:
    """
    Генерирует ссылку на оплату через CLICK.
    amount_uzs — сумма в узбекских сумах.
    """
    merchant_id = config.CLICK_SERVICE_ID
    amount = int(amount_uzs)
    return_url = f"{config.WEBHOOK_URL}/paid/{order_id}"

    params = {
        "service_id": merchant_id,
        "merchant_id": merchant_id,
        "amount": amount,
        "transaction_param": order_id,
        "return_url": return_url,
    }
    return f"https://my.click.uz/services/pay?{urlencode(params)}"


async def check_payment(order_id: int) -> bool:
    """
    Проверяет статус платежа у CLICK API.
    В боевом режиме — через webhook. Здесь — polling для кнопки «Я оплатил».
    """
    # TODO: реализовать проверку через CLICK API после получения credentials
    # Пока возвращаем False — пользователю нужно нажать "Я оплатил"
    return False
