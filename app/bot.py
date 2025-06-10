import os
import asyncio
import logging
from settings.database import default_data
from handlers import *  # add handlers
from crons import *  # add crons


def check_db() -> None:

    if not os.path.exists('database.db'):
        print('database not found')
    default_data()
    

async def run_bot():
    
    try:
        
        logging.basicConfig(
            level=logging.INFO,
            format='[%(asctime)s] %(levelname)s:%(name)s: %(message)s',
            handlers=[
                logging.FileHandler("bot.log", encoding='utf-8')
            ]
        )
        logger = logging.getLogger("main")
    
        check_db()

        print("bot is online . . .")
        await client.run_until_disconnected()
    
    except KeyboardInterrupt:
        print("bot is offline . . .")
    
    except Exception as e:
        print("error in run bot : ", e)
        
    finally:
        if client.is_connected():
            await client.disconnect()

if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    loop.run_until_complete(run_bot())
    