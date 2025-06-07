from backend.routers import app
import uvicorn


async def run_back():
    try:
        print("back-end is online . . .")
        config = uvicorn.Config(app=app, host="127.0.0.1", port=8000, log_level="info")
        server = uvicorn.Server(config)
        await server.serve()
    
    except KeyboardInterrupt:
        print("back-end is offline . . .")
    
    except Exception as e:
        print("error in run_back : ", e)
