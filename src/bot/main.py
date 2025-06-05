import os
import logging
from bot.settings.database import create_tables, default_data
from bot.handlers import *


def check_db() -> None:

    if not os.path.exists('database.db'):
        print('database not found')
        create_tables()
    default_data()
    

def main():
    
    try:
    
        check_db()

        logging.basicConfig(filename="log.txt", filemode="a",format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
        logger = logging.getLogger(__name__)

        print("Bot Runned")
        client.run_until_disconnected()
    
    except Exception as e:
        print("error in run bot : ", e)
        exit(1)


