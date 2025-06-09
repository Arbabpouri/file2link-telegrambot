from telethon import Button
from bot.buttons.inline_buttons import InlineButtons
from bot.settings.config import SUPPORT_USERNAME, HALF_PRICE_DOMAIN, FREE_PRICE_DOMAIN, FULL_PRICE_DOMAIN, CREATOR_USERNAME
from bot.settings.database import ChannelModel



class UrlButtonString:
    CONTACT_US = "✍🏻| پیام به ادمین |✍🏻"
    SUPPORT_CHANNEL = "💢| کانال پشتیبانی |💢"
    BOT_CREATOR = "🤖| طراحی ربات |🤖"
    FREE_URL = "🧨 دانلود رایگان 🧨"
    HALF_URL = "⚡ دانلود نیم بها ⚡"
    FULL_URL = "📍 دانلود تمام بها 📍"
    

class UrlButtons:
    
    
    CONTACT_US = (
        (
            Button.url(text=UrlButtonString.CONTACT_US, url=f"t.me/{SUPPORT_USERNAME}"),
        ),
        (
            Button.url(text=UrlButtonString.BOT_CREATOR, url=f"t.me/{CREATOR_USERNAME}"),
        ),
    )

    @staticmethod
    async def support_channel(support_channel_url: str):
                
        return (
            (
                Button.url(text=UrlButtonString.SUPPORT_CHANNEL, url=support_channel_url),
            ),
        )
    

    @staticmethod
    async def channels_locked(channels: list[ChannelModel], invited_user_id: int | None = None):
                
        buttons = []

        for channel in channels:
            
            buttons.append(
                (
                    Button.url(text=channel.channel_name, url=channel.channel_url),
                )
            )

        buttons.append(
            (
                InlineButtons.check_joined(invited_user_id),
            )
        )

        return buttons


    @staticmethod
    def file2link_url(file_code: str):
        buttons = []
        
        if FREE_PRICE_DOMAIN:
            buttons.append(
                (
                    Button.url(text=UrlButtonString.FREE_URL, url=f"{FREE_PRICE_DOMAIN}{file_code}"),
                )
            )
        
        if HALF_PRICE_DOMAIN:
            buttons.append(
                (
                    Button.url(text=UrlButtonString.HALF_URL, url=f"{HALF_PRICE_DOMAIN}{file_code}"),
                )
            )
        
        if FULL_PRICE_DOMAIN:
            buttons.append(
                (
                    Button.url(text=UrlButtonString.FULL_URL, url=f"{FULL_PRICE_DOMAIN}{file_code}"),
                )
            )
            
        return buttons if buttons else None
