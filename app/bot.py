import os
import asyncio
import logging
from settings.database import default_data
from handlers import *  # add handlers
from crons import *  # add crons



if __name__ == "__main__":
    
    try:
        
        logging.basicConfig(
            level=logging.INFO,
            format='[%(asctime)s] %(levelname)s:%(name)s: %(message)s',
            handlers=[
                logging.FileHandler("bot.log", encoding='utf-8'),
            ]
        )
        
        logging.getLogger("telethon").setLevel(logging.INFO)
    
        if not os.path.exists('database.db'):
            print('database not found')
        default_data()

        print("bot is online . . .")
        client.run_until_disconnected()
    
    except KeyboardInterrupt:
        print("bot is offline . . .")
    
    except Exception as e:
        print("error in run bot : ", e)
        
    