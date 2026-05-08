import os

from dotenv import load_dotenv

load_dotenv()


def _env_bool(name: str, default: str = "0") -> bool:
    return os.getenv(name, default).strip().lower() in {"1", "true", "yes", "on"}


def _env_int(name: str, default: str) -> int:
    return int(os.getenv(name, default))


def _env_float(name: str, default: str) -> float:
    return float(os.getenv(name, default))


def _admin_ids() -> list[int]:
    return [int(i) for i in os.getenv("ADMIN_IDS", "").split(",") if i.strip()]


class Config:
    def __init__(self):
        self.ENV: str = os.getenv("ENV", "development").strip().lower()
        self.BOT_TOKEN: str = os.getenv("BOT_TOKEN", "")
        self.ADMIN_IDS: list[int] = _admin_ids()
        self.TG_PAY_TOKEN: str = os.getenv("TG_PAY_TOKEN", "")
        self.SUPPORT_USERNAME: str = os.getenv("SUPPORT_USERNAME", "support").lstrip("@")
        self.LOG_CHANNEL_ID: int = _env_int("LOG_CHANNEL_ID", "0")
        self.CLICK_TOKEN: str = os.getenv("CLICK_TOKEN", "")
        self.CLICK_SERVICE_ID: str = os.getenv("CLICK_SERVICE_ID", "")
        self.SENDER_API_ID: int = _env_int("SENDER_API_ID", "0")
        self.SENDER_API_HASH: str = os.getenv("SENDER_API_HASH", "")
        self.SENDER_PHONE: str = os.getenv("SENDER_PHONE", "")
        self.STARS_LOW_BALANCE: int = _env_int("STARS_LOW_BALANCE", "500")
        self.WEBHOOK_URL: str = os.getenv("WEBHOOK_URL", "https://yourdomain.com")
        self.DB_PATH: str = os.getenv("DB_PATH", "bot.db")
        self.DB_BUSY_TIMEOUT_MS: int = _env_int("DB_BUSY_TIMEOUT_MS", "5000")
        self.REDIS_URL: str = os.getenv("REDIS_URL", "")
        self.REQUIRE_REDIS: bool = _env_bool("REQUIRE_REDIS", "0")
        self.REF_PERCENT: float = _env_float("REF_PERCENT", "5")
        self.MAX_ORDERS_PER_HOUR: int = _env_int("MAX_ORDERS_PER_HOUR", "10")

    def validate_runtime(self):
        errors = []
        if not self.BOT_TOKEN or self.BOT_TOKEN == "YOUR_BOT_TOKEN":
            errors.append("BOT_TOKEN is required")
        if not self.ADMIN_IDS:
            errors.append("ADMIN_IDS must contain at least one Telegram user id")
        if not self.TG_PAY_TOKEN:
            errors.append("TG_PAY_TOKEN is required while Telegram payments are enabled")
        if self.REQUIRE_REDIS and not self.REDIS_URL:
            errors.append("REDIS_URL is required when REQUIRE_REDIS=1")
        if self.ENV == "production" and not self.REDIS_URL:
            errors.append("REDIS_URL is required when ENV=production")
        if errors:
            raise RuntimeError("Invalid configuration: " + "; ".join(errors))


config = Config()
