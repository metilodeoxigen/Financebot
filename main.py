import os

from aiogram import Bot, Dispatcher
from dotenv import load_dotenv

load_dotenv()

botToken = os.getenv("BOT_TOKEN")

if botToken is None:
    raise ValueError("Token not detected")

bot = Bot(token=botToken)
dp = Dispatcher()


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        import asyncio

        asyncio.run(main())
    except KeyboardInterrupt:
        pass
