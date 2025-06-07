from backend.routers import app
import uvicorn
import ssl

async def run_back():
    try:
        print("back-end is online . . .")
        config = uvicorn.Config(
            app=app, 
            host="127.0.0.1", 
            port=8080, 
            log_level="info",
            ssl_keyfile=r"backend/mtls/letsencrypt/privkey.pem",
            ssl_certfile=r"backend/mtls/letsencrypt/fullchain.pem",

            ssl_ca_certs=r"backend/mtls/certs/fullchain.pem",
            ssl_cert_reqs=ssl.CERT_REQUIRED
            )
        server = uvicorn.Server(config)
        await server.serve()
    
    except KeyboardInterrupt:
        print("back-end is offline . . .")
    
    except Exception as e:
        print("error in run_back : ", e)
