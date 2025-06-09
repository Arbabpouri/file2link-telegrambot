import asyncio
import logging
from bot.bot import run_bot
from backend.run_backend import run_back

logging.basicConfig(
    level=logging.INFO,
    format='[%(asctime)s] %(levelname)s:%(name)s: %(message)s',
    handlers=[
        logging.FileHandler("app.log", encoding='utf-8')
    ]
)
logger = logging.getLogger("main")

def main():
    try:
        loop = asyncio.get_event_loop()
        loop.create_task(run_back())
        loop.run_until_complete(run_bot())
    except KeyboardInterrupt:
        logger.info("App is offline by keyboard interrupt.")
    except Exception:
        logger.exception("Error in run bot/back")

if __name__ == "__main__":
    try:
        main()
    except Exception:
        logger.exception("Error in run application")
