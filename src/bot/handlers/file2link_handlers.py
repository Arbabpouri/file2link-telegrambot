# region imports

from telethon.events import NewMessage, StopPropagation
from telethon.custom import Message
from shortuuid import uuid
from bot.functions.filters_functions import filter_file2link
from bot.settings.client import client
from bot.settings.config import MAX_FILE_SIZE, MAX_FILE_PER_DAY
from bot.settings.database import SessionLocal, UserModel
from bot.settings.strings import PER_DAY_LIMIT, FILE_IS_TOO_BIG
# endregion



# region NewMessage Handlers

@client.on(NewMessage(incoming=True, func=filter_file2link))
async def file2link(event: Message) -> None:
    try:
                
        
        with SessionLocal() as session:
            user = session.query(UserModel).filter_by(user_id=event.sender_id).first()
            if not user:
                return
            elif user.file_count_today > MAX_FILE_PER_DAY:
                await event.reply(PER_DAY_LIMIT)
                return
        
        file_size = event.media.document.size / (1024 * 1024)  # Convert bytes to MB
        
        if file_size > MAX_FILE_SIZE:
            await event.reply(FILE_IS_TOO_BIG)
            return
        
        
        mime_type = event.media.document.mime_type.split('/')[-1]
        file_code = uuid()
        
    
    
    except Exception as e:
        print(f"Error in file2link handler: {e}")

    finally:
        
        
        raise StopPropagation
    