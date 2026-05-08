import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.fsm.storage.memory import MemoryStorage

from config import config
from database.db import init_db
from handlers.handlers import router

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
log = logging.getLogger(__name__)


def build_storage():
    if config.REDIS_URL:
        try:
            from aiogram.fsm.storage.redis import RedisStorage

            return RedisStorage.from_url(config.REDIS_URL)
        except Exception as e:
            raise RuntimeError(f"Redis FSM storage is not available: {e}") from e

    if config.ENV == "production" or config.REQUIRE_REDIS:
        raise RuntimeError("Redis FSM storage is required in production")

    log.warning("Using MemoryStorage. Set REDIS_URL for persistent FSM storage.")
    return MemoryStorage()


async def main():
    config.validate_runtime()
    init_db()
    log.info("✅ База данных готова")

    # Запускаем MTProto клиент для автовыдачи
    try:
        from sender.stars_sender import stars_sender
        await stars_sender.start()
    except Exception as e:
        log.warning(f"Stars sender не запущен: {e}")

    bot = Bot(
        token=config.BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dp = Dispatcher(storage=build_storage())
    dp.include_router(router)

    log.info("🤖 Бот запущен!")
    try:
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    finally:
        # Останавливаем sender при завершении
        try:
            from sender.stars_sender import stars_sender
            await stars_sender.stop()
        except Exception:
            pass


if __name__ == "__main__":
    asyncio.run(main())
