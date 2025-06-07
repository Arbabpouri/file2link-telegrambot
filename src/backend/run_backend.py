import uvicorn
import asyncio
from backend.routers import app
from bot.settings.config import PORT

async def run_back():
    try:
        print("back-end is online . . .")
        config = uvicorn.Config(
            app=app, 
            host="127.0.0.1", 
            port=PORT, 
            log_level="info",
            ssl_keyfile=r"backend/mtls/privkey.pem",
            ssl_certfile=r"backend/mtls/fullchain.pem",
        )
        server = uvicorn.Server(config)
        await server.serve()
    
    except KeyboardInterrupt:
        print("back-end is offline . . .")
        
    except asyncio.CancelledError:
        print("FastAPI backend task cancelled.")
    
    except Exception as e:
        print("error in run_back : ", e)
