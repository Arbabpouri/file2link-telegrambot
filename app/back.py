import asyncio
import logging
from aiohttp import web
from urllib.parse import quote
from telethon.types import PeerChannel
from telethon import TelegramClient
from settings.database import SessionLocal, FileModel
from settings.config import API_ID, API_HASH, PORT
import ssl
ssl_context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
ssl_context.load_cert_chain(certfile="./mtls/fullchain.pem", keyfile="./mtls/privkey.pem")
ssl_context.verify_mode = ssl.CERT_REQUIRED 


CHUNK_SIZE = 1024 * 1024 * 3

client = TelegramClient(session="Downloader", api_id=API_ID, api_hash=API_HASH)


async def on_startup(app):
    await client.start(bot_token="123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11")
    logging.info("Telegram client connected.")


async def on_cleanup(app):
    await client.disconnect()
    logging.info("Telegram client disconnected.")


async def stream_from_telegram(media):
    
    try:
        async for chunk in client.iter_download(media, chunk_size=CHUNK_SIZE, request_size=32):
            await asyncio.sleep(0.5)
            yield chunk
        
    except Exception as e:
        logging.error(f"Error in stream_from_telegram: {e}")
        raise


async def download_handler(request):

    file_id = request.match_info.get("file_id")
    
    try:

        with SessionLocal() as session:
            
            file = session.query(FileModel).filter_by(uuid=file_id).first()
            if not file:
                return web.json_response({"detail": "media not found"}, status=404)
        
        media = await client.get_messages(PeerChannel(file.save_in_channel_id), ids=file.save_message_id)
        if not media or not media.media:
            return web.json_response({"detail": "media not found"}, status=404)
        
        headers = {
            "Content-Disposition": f"attachment; filename*=UTF-8''{quote(file.file_name)}",
            "Content-Length": str(int(file.size * 1024 * 1024)),
            "Content-Type": file.mime_type,
            "Content-Encoding": "identity",
            "Connection": "keep-alive",
            "Accept-Ranges": "bytes",
        }
        
        response = web.StreamResponse(headers=headers)
        await response.prepare(request)
        async for chunk in client.iter_download(media, request_size=CHUNK_SIZE):
            await response.write(chunk)
        
        await response.write_eof()
        return response
    
    except Exception as e:
        logging.error(f"Error in download_handler: {e}")
        return web.json_response({"detail": "Internal server error"}, status=500)


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format='[%(asctime)s] %(levelname)s:%(name)s: %(message)s',
        handlers=[logging.FileHandler("back.log", encoding='utf-8')]
    )
    logging.info("back-end is online . . .")
    
    app = web.Application()
    app.router.add_get("/download/{file_id}", download_handler)
    app.on_startup.append(on_startup)
    app.on_cleanup.append(on_cleanup)
    
    web.run_app(app, port=PORT, host="127.0.0.1", ssl_context=ssl_context)
