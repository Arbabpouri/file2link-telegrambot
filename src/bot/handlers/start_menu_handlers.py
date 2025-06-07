# region imports

from telethon.events import CallbackQuery, NewMessage, StopPropagation
from bot.buttons.text_buttons import TextButtons, TextButtonsString
from bot.buttons.url_buttons import UrlButtons
from bot.functions.filters_functions import filter_user_move
from bot.settings.strings import CONTACT_US, SELECT, referral_reply, referral_banner, FILE2LINK
from bot.settings.config import REFERRAL_IMAGE_ADDRESS
from bot.settings.client import client
from bot.settings.database import SessionLocal, UserModel, ConfigsModel

# endregion


# region NewMessage Handlers

# NewMessage handler, back to start menu panel
@client.on(event=NewMessage(incoming=True, pattern=fr"({TextButtonsString.RULES})", func=filter_user_move))
async def rules(event: CallbackQuery.Event) -> None:
    
    try:
        with SessionLocal() as session:
            configs = session.query(ConfigsModel).first()
            await event.reply(configs.rules_text, buttons=TextButtons.START_MENU)
    
    finally:
        raise StopPropagation
    
    
# NewMessage handler, back to start menu panel
@client.on(event=NewMessage(incoming=True, pattern=fr"({TextButtonsString.HELP})", func=filter_user_move))
async def help(event: CallbackQuery.Event) -> None:
    
    try:
        with SessionLocal() as session:
            configs = session.query(ConfigsModel).first()
            await event.reply(configs.help_text, buttons=await UrlButtons.support_channel(configs.support_channel_url))
    
    finally:
        raise StopPropagation
    

# NewMessage handler, back to start menu panel
@client.on(event=NewMessage(incoming=True, pattern=fr"({TextButtonsString.CONTACT_US})", func=filter_user_move))
async def contact_us(event: CallbackQuery.Event) -> None:
    
    try:
        await event.reply(CONTACT_US, buttons=UrlButtons.CONTACT_US)
    
    finally:
        raise StopPropagation
    
    
# NewMessage handler, back to start menu panel
@client.on(event=NewMessage(incoming=True, pattern=fr"({TextButtonsString.DEPOSIT_PANEL})", func=filter_user_move))
async def deposit(event: CallbackQuery.Event) -> None:
    
    try:
    
        await event.reply(SELECT, buttons=TextButtons.DEPOSIT_PLAN)
    
    finally:
        raise StopPropagation
    
    
# NewMessage handler, back to start menu panel
@client.on(event=NewMessage(incoming=True, pattern=fr"({TextButtonsString.REFERRAL})", func=filter_user_move))
async def referral(event: CallbackQuery.Event) -> None:
    
    try:
    
        with SessionLocal() as session:
            configs = session.query(ConfigsModel).first()
            user = session.query(UserModel).filter_by(user_id=event.sender_id).first()
            message = await client.send_file(entity=event.chat_id, file=REFERRAL_IMAGE_ADDRESS, caption=referral_banner(event.sender_id, configs))
            await client.send_message(entity=event.chat_id, message=referral_reply(user, configs), buttons=TextButtons.DEPOSIT_PLAN, reply_to=message)
    except Exception as e:
        print(e)

    finally:
        raise StopPropagation


# NewMessage handler, File2Link
@client.on(event=NewMessage(incoming=True, pattern=fr"({TextButtonsString.FILE2LINK})", func=filter_user_move))
async def file2link_text(event: CallbackQuery.Event) -> None:
    
    try:
        
        await event.reply(FILE2LINK)

    except Exception as e:
        print(e)

    finally:
        raise StopPropagation


# endregion
