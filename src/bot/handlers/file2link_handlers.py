# region imports

from telethon.events import NewMessage, StopPropagation
from telethon.custom import Message
from telethon.types import PeerChannel, DocumentAttributeFilename
from shortuuid import uuid
from bot.functions.filters_functions import filter_file2link
from bot.settings.client import client
from bot.settings.config import MAX_FILE_SIZE, MAX_FILE_PER_DAY, CHANNEL_ID_FOR_SAVE_FILES
from bot.settings.database import SessionLocal, UserModel, FileModel
from bot.settings.strings import PER_DAY_LIMIT, FILE_IS_TOO_BIG, file2link_url
from bot.functions.step_functions import set_step, delete_step, Parts
from bot.buttons.url_buttons import UrlButtons
# endregion



# region NewMessage Handlers

@client.on(NewMessage(incoming=True, func=filter_file2link))
async def file2link(event: Message) -> None:
    try:
        
        set_step(event.sender_id, Parts.FILE2LINK)
        
        with SessionLocal() as session:
            user = session.query(UserModel).filter_by(user_id=event.sender_id).first()
            if not user:
                return
            
            file_size = event.media.document.size / (1024 * 1024)  # Convert bytes to MB
            
            if file_size > MAX_FILE_SIZE:
                await event.reply(FILE_IS_TOO_BIG)
                return
            
            
            elif user.file_count_today >= MAX_FILE_PER_DAY:
                if user.balance > 0:
                    user.balance -= 1
                else:
                    await event.reply(PER_DAY_LIMIT)
                    return
            
            file_name = None
            for attr in event.media.document.attributes:
                if isinstance(attr, DocumentAttributeFilename):
                    file_name = attr.file_name
            
            file_uuid = uuid()
            buttons = UrlButtons.file2link_url(file_code=file_uuid)
            
            file = FileModel(
                uuid=file_uuid,
                mime_type=event.media.document.mime_type,
                size=file_size,
                user=user,
                save_in_channel_id=CHANNEL_ID_FOR_SAVE_FILES,
                file_name=file_name if file_name else f"{file_uuid}.{event.media.document.mime_type.split('/')[-1]}",
            )
            text = file2link_url(file=file)
            
            save_file = await client.send_message(
                entity=PeerChannel(CHANNEL_ID_FOR_SAVE_FILES), 
                message=text,
                file=event.media,
                buttons=buttons
            )
            
            file.save_message_id = save_file.id
            
            user.file_count_today += 1
            session.add(file)
            session.commit()
        
        await event.reply(text, buttons=buttons)
        
    except Exception as e:
        print(f"Error in file2link handler: {e}")

    finally:
        
        delete_step(event.sender_id)
        raise StopPropagation
    