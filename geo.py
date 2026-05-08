"""
geo.py — Определение страны по GPS координатам.
Использует OpenStreetMap Nominatim (бесплатно, без API ключа).
"""
import aiohttp
from typing import Optional

async def coords_to_country(lat: float, lon: float) -> Optional[str]:
    """Возвращает ISO код страны (2 буквы) например: "RU", "DE", "US". None если не удалось."""
    url = "https://nominatim.openstreetmap.org/reverse"
    params = {"lat": lat, "lon": lon, "format": "json", "zoom": 3, "addressdetails": 1}
    headers = {"User-Agent": "TelegramStarsBot/1.0"}
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, params=params, headers=headers,
                                   timeout=aiohttp.ClientTimeout(total=5)) as resp:
                data = await resp.json()
                code = data.get("address", {}).get("country_code", "").upper()
                return code if code else None
    except Exception:
        return None
