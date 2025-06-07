import os
from bot.settings.database import default_data
from bot.handlers import *  # add handlers
from bot.crons import *  # add crons


def check_db() -> None:

    if not os.path.exists('database.db'):
        print('database not found')
    default_data()
    

async def run_bot():
    
    try:
    
        check_db()

        print("bot is online . . .")
        await client.run_until_disconnected()
    
    except KeyboardInterrupt:
        print("bot is offline . . .")
    
    except Exception as e:
        print("error in run bot : ", e)
        exit(1)
        
    finally:
        if client.is_connected():
            await client.disconnect()

