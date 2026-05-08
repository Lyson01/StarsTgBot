"""currency.py — Курсы валют с кешем на 1 час. Бесплатный API."""
import aiohttp
import time
from typing import Dict

_cache: Dict[str, float] = {}
_cache_time: float = 0
CACHE_TTL = 3600

async def _fetch_rates() -> Dict[str, float]:
    url = "https://api.exchangerate-api.com/v4/latest/USD"
    async with aiohttp.ClientSession() as s:
        async with s.get(url, timeout=aiohttp.ClientTimeout(total=10)) as r:
            data = await r.json()
            return data.get("rates", {})

async def get_rates() -> Dict[str, float]:
    global _cache, _cache_time
    if _cache and (time.time() - _cache_time) < CACHE_TTL:
        return _cache
    try:
        _cache = await _fetch_rates()
        _cache_time = time.time()
    except Exception:
        if not _cache:
            _cache = {"USD": 1.0}
    return _cache

async def convert(amount_usd: float, currency: str) -> float:
    if currency == "USD":
        return amount_usd
    rates = await get_rates()
    return amount_usd * rates.get(currency, 1.0)

async def format_price(amount_usd: float, currency: str, symbol: str) -> str:
    local = await convert(amount_usd, currency)
    if local >= 100:
        return f"{local:,.0f} {symbol}"
    elif local >= 1:
        return f"{local:.2f} {symbol}"
    else:
        return f"{local:.3f} {symbol}"
