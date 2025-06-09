from fastapi import FastAPI, status
from fastapi.responses import StreamingResponse, JSONResponse
from pydantic import BaseModel
from urllib.parse import quote
from telethon.types import PeerChannel
import asyncio
from bot.settings.database import SessionLocal, FileModel
from bot.settings.client import client

CHUNK_SIZE = 5 * 1024 * 1024

app = FastAPI()

class DownloadFile(BaseModel):
    message: str    


@app.on_event("shutdown")
async def shutdown_event():
    pass


@app.get("/download/{file_id}", status_code=status.HTTP_200_OK)
async def download_file(file_id: str):
    try:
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
                    return
                except Exception as e:
                    print("Error in iter_file:", e)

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
            DownloadFile(message="error").model_dump(),
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

