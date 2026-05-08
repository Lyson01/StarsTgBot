import os
from dotenv import load_dotenv
load_dotenv()

class Config:
    BOT_TOKEN: str         = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN")
    ADMIN_IDS: list        = [int(i) for i in os.getenv("ADMIN_IDS", "").split(",") if i.strip()]
    TG_PAY_TOKEN: str      = os.getenv("TG_PAY_TOKEN", "")
    SUPPORT_USERNAME: str  = os.getenv("SUPPORT_USERNAME", "support").lstrip("@")
    LOG_CHANNEL_ID: int    = int(os.getenv("LOG_CHANNEL_ID", "0"))
    CLICK_TOKEN: str       = os.getenv("CLICK_TOKEN", "")
    CLICK_SERVICE_ID: str  = os.getenv("CLICK_SERVICE_ID", "")
    # MTProto аккаунт для автовыдачи Stars/Premium
    # Получить API_ID и API_HASH: https://my.telegram.org → API development tools
    SENDER_API_ID: int     = int(os.getenv("SENDER_API_ID", "0"))
    SENDER_API_HASH: str   = os.getenv("SENDER_API_HASH", "")
    SENDER_PHONE: str      = os.getenv("SENDER_PHONE", "")
    STARS_LOW_BALANCE: int = int(os.getenv("STARS_LOW_BALANCE", "500"))
    WEBHOOK_URL: str       = os.getenv("WEBHOOK_URL", "https://yourdomain.com")
    DB_PATH: str           = os.getenv("DB_PATH", "bot.db")
    REF_PERCENT: float     = float(os.getenv("REF_PERCENT", "5"))
    MAX_ORDERS_PER_HOUR: int = int(os.getenv("MAX_ORDERS_PER_HOUR", "10"))

config = Config()
