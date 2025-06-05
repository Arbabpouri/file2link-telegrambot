import asyncio
from bot.main import main as run_bot
from threading import Thread
# from backend.main import main as run_backend


if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    # loop.create_task()
    
    loop.run_until_complete(run_bot())

    # bot = Thread(target=run_bot, )
    
    # bot.start()