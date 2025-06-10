import asyncio
import uvicorn
import logging
from fastapi import FastAPI, status
from fastapi.responses import StreamingResponse, JSONResponse
from pydantic import BaseModel
from urllib.parse import quote
from telethon.types import PeerChannel
from telethon import TelegramClient
from settings.database import SessionLocal, FileModel
from settings.config import API_ID, API_HASH, PORT

app = FastAPI()

CHUNK_SIZE = 25 * 1024 * 1024


client = TelegramClient(
    session="Downloader",
    api_id=API_ID,
    api_hash=API_HASH
)

class DownloadFile(BaseModel):
    message: str    


@app.get("/download/{file_id}", status_code=status.HTTP_200_OK)
async def download_file(file_id: str):
    try:
        try:
            client.start(bot_token="123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11")
        except: pass
        with SessionLocal() as session:
            file = session.query(FileModel).filter_by(uuid=file_id).first()
            if not file:
                return JSONResponse(
                    DownloadFile(message="media not found").model_dump(),
                    status_code=status.HTTP_404_NOT_FOUND
                )
            
            media = await client.get_messages(PeerChannel(file.save_in_channel_id), ids=file.save_message_id)
            if not media:
                return JSONResponse(
                    DownloadFile(message="media not found").model_dump(),
                    status_code=status.HTTP_404_NOT_FOUND
                )

            async def iter_file():
                try:
                    async for chunk in client.iter_download(media, chunk_size=CHUNK_SIZE):
                        yield chunk
                except (asyncio.CancelledError, GeneratorExit):
                    raise 
                except Exception as e:
                    print("Error in iter_file:", e)
                    raise

            headers = {
                "Content-Disposition": f"attachment; filename*=UTF-8''{quote(file.file_name)}",
                "Content-Length": str(int(file.size * 1024 * 1024)),
                "Content-Type": file.mime_type,
                "Accept-Ranges": "bytes",
            }

            return StreamingResponse(iter_file(), media_type=file.mime_type, headers=headers)

    except Exception as e:
        print("error in back_end:download_file : ", e)
        return JSONResponse(
            DownloadFile(message="Internal server error").model_dump(),
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


if __name__ == "__main__":
    try:
        
        logging.basicConfig(
            level=logging.INFO,
            format='[%(asctime)s] %(levelname)s:%(name)s: %(message)s',
            handlers=[
                logging.FileHandler("back.log", encoding='utf-8')
            ]
        )
        
        print("back-end is online . . .")
        uvicorn.run(
            app=app, 
            host="0.0.0.0", 
            port=443, 
            log_level="info",
            ssl_keyfile=r"./mtls/privkey.pem",
            ssl_certfile=r"./mtls/fullchain.pem",
        )
    
    except KeyboardInterrupt:
        print("back-end is offline . . .")
        
    except asyncio.CancelledError:
        print("FastAPI backend task cancelled.")
    
    except Exception as e:
        print("error in run_back : ", e)
        raise e
        
    