from typing import Iterable
from bot.models.channel_model import ChannelModel
from bot.models.config_model import ConfigsModel
from bot.settings.database import UserModel, FileModel
from bot.settings.config import BOT_USERNAME, STOREGE_PERIOD

# region functions

def bot_stats(users: int, channels: int) -> str:
    return (
        f"📊 آمار ربات:\n"
        f"┣ کاربران: {users} نفر\n"
        f"┗ کانال‌های فعال: {channels}\n"
    )

def my_account(user: UserModel) -> str:
    return (
        f"👤 حساب کاربری:\n"
        f"┣ شناسه: <code>{user.user_id}</code>\n"
        f"┣ موجودی: {user.balance:,} سکه\n"
        f"┗ زیرمجموعه‌ها: {len(user.user_referrals)} نفر\n"
    )

def referral_banner(user_id: int, referral_info: ConfigsModel) -> str:
    return (
        "📤 ربات تبدیل فایل به لینک!\n\n"
        "🔗 هر نوع فایلی را به لینک دانلود تبدیل کنید:\n"
        "• فایل‌های حجیم\n• ویدیو\n• عکس\n• اسناد\n\n"
        f"🎁 هدیه ویژه {referral_info.entry_prize:,} سکه ای برای کاربران جدید!\n\n"
        f"👇 هم‌اکنون از طریق لینک زیر استفاده را آغاز کنید:\n"
        f"https://t.me/{BOT_USERNAME}/?start={user_id}"
    )

def referral_reply(user: UserModel, referral_info: ConfigsModel) -> str:
    return (
        f"📣 دوستان خود را دعوت کنید!\n\n"
        f"• با هر دعوت موفق: {referral_info.referral_bonus:,} سکه پاداش\n"
        f"• زیرمجموعه‌های فعلی: {len(user.user_referrals)} نفر\n\n"
        "✍️ لینک اختصاصی خود را برای دیگران ارسال کنید"
    )

def show_admins(admins: Iterable[UserModel]) -> str:
    message = "🔷 لیست مدیران:\n\n"
    for index, admin in enumerate(admins, 1):
        message += f"{index}. کاربر <code>{admin.user_id}</code>\n"
    return message

def message_sended(success_num: int) -> str:
    return f"✅ پیام با موفقیت برای {success_num} کاربر ارسال شد"

def channel_deleted(channel: ChannelModel) -> str:
    return (
        "🗑 کانال حذف شده:\n\n"
        f"▫️ شناسه: {channel.channel_id}\n"
        f"▫️ نام: {channel.channel_name}\n"
        f"▫️ لینک: {channel.channel_url}\n\n"
        "⚠ دلیل: حذف ربات از مدیریت"
    )

def referral_bonus(invited_user_id: int, amount: int) -> str:
    return (
        f"🎉 زیرمجموعه جدید!\n\n"
        f"• کاربر دعوت شده: <code>{invited_user_id}</code>\n"
        f"• پاداش دریافتی: {amount:,} سکه\n"
        "💸 این مبلغ به حساب شما اضافه شد"
    )

def user_info(user: UserModel) -> str:
    return (
        "📋 اطلاعات کاربر:\n\n"
        f"• شناسه: {user.user_id}\n"
        f"• موجودی: {user.balance:,} سکه\n"
        f"• زیرمجموعه‌ها: {len(user.users_referrals)} نفر"
    )

def file2link_url(file: FileModel) -> str:
    return (
        f"🔗 لینک فایل شما آماده است!\n\n"
        f"▫️ نام فایل: {file.file_name}\n"
        f"▫️ حجم: {file.size} مگابایت\n"
        f"▫️ اعتبار لینک: {STOREGE_PERIOD} ساعت\n\n"
        "⚠️ نکات مهم:\n"
        "• VPN/پروکسی خود را خاموش کنید\n"
        "• فقط با IP ایران قابل دانلود است"
    )

# endregion

# region variables

START_MENU = "🌟 به ربات تبدیل فایل به لینک خوش آمدید! لطفاً گزینه مورد نظر را انتخاب کنید:"
ADMIN_PANEL = "🔐 پنل مدیریتی | دسترسی‌های ادمین"
CONTACT_US = "📮 جهت پیگیری درخواست‌ها با ما تماس بگیرید"
SELECT = "🔻 لطفاً یک گزینه انتخاب کنید:"
BACKED = "↩️ به منوی قبلی بازگشتید"
NEW_UPDATE = "🆕 این قابلیت به‌زودی اضافه خواهد شد"
CANCELED = "❌ عملیات لغو شد"
DELETED = "🗑️ با موفقیت حذف شد"
ADDED = "✅ با موفقیت افزوده شد"
NO_YOU = "⛔ امکان اجرا برای خودتان وجود ندارد"
IS_CREATOR = "⚠️ این کاربر سازنده ربات است"
USER_EXIST = "👤 کاربر در لیست موجود است"
USER_NOT_EXIST = "🔍 کاربر یافت نشد. لطفاً شناسه را بررسی کنید"
ENTER_USER_ID = "🆔 لطفاً شناسه عددی کاربر را وارد کنید:"
ENTER_TEXT = "📝 متن مورد نظر را ارسال کنید:"
ENTER_VALUE = "🔢 لطفاً مقدار عددی وارد کنید:"
ADD_CHANNEL = "➕ ربات را در کانال ادمین کنید، سپس پیامی از کانال فوروارد کنید"
ENTER_URL = "🌐 لینک کانال را ارسال کنید:"
PLEASE_START_BOT = "▶️ لطفاً ابتدا ربات را استارت کنید"
ENTER_NUMBER = "🔣 فقط مقادیر عددی مجاز است"
BOT_NOT_ADMIN = "🤖 ربات در کانال ادمین نیست"
ERROR = "❗ خطا در پردازش! لطفاً دوباره تلاش کنید"
UPDATED = "🔄 اطلاعات با موفقیت بروزرسانی شد"
TEXT_IS_LONG = "📏 متن ارسالی بسیار طولانی است"
ENTER_MESSAGE = "✉️ پیام خود را ارسال کنید:"
SENDING = "🔄 در حال ارسال..."
CHANNEL_ALREADY_EXIST = "⚠️ این کانال قبلاً ثبت شده است"
JOIN_TO_CHANNELS = "📣 برای استفاده از ربات، ابتدا در کانال‌های زیر عضو شوید:"
NOT_SEND = "🚫 ارسال ناموفق! کاربر ربات را بلاک کرده است"
PER_DAY_LIMIT = "⏳ سقف روزانه استفاده تکمیل شد. لطفاً فردا مراجعه کنید"
FILE_IS_TOO_BIG = "⚖️ حجم فایل بیش از حد مجاز است"
FILE2LINK = "🔗 برای دریافت لینک دانلود مستقیم، فایل مورد نظر رو واسه ربات فوروارد کن"

# endregion
