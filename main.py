import asyncio
from aiogram import Bot, Dispatcher
from config import TOKEN
from handlers import router, logger
import logging
import sys

bot = Bot(token=TOKEN)
dp = Dispatcher()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    stream=sys.stdout,
)


async def main():
    dp.include_router(router)
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        logger.info("bot start")
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
