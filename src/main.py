import asyncio
from bot.bot import run_bot
from backend.run_backend import run_back


def main():
    
    try:
        
        loop = asyncio.get_event_loop()
        loop.create_task(run_back())
        loop.create_task(run_bot())
        loop.run_forever()
        
    except KeyboardInterrupt:
        print("app is offline . . .")
        
    except Exception as e:
        
        print("error in run bot/back : ", e)


if __name__ == "__main__":
    
    try:
        main()
    
    except Exception as e:
        print("error in run application : ", e)