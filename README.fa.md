🌐 [English](README.md) · **فارسی**

# ربات تلگرام تبدیل فایل به لینک (File2Link)

یک ربات تلگرام و بک‌اند استریم HTTP غیرهمزمان مبتنی بر **Telethon**، **aiohttp**، **SQLAlchemy** و **Redis** که فایل‌های تلگرامی را بدون ذخیره‌سازی روی دیسک به لینک دانلود مستقیم (رایگان، نیم‌بهای داخلی و تمام‌بها) تبدیل می‌کند.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Telethon](https://img.shields.io/badge/Telethon-1.39.0-26A5E4)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0.40-red)
![Alembic](https://img.shields.io/badge/Alembic-1.15.2-orange)
![Redis](https://img.shields.io/badge/Redis-5.2.1-DC382D)

---

## امکانات

- **تبدیل مستقیم فایل به لینک**: کاربران فایل یا مدیای خود (`MessageMediaDocument`) را در چت خصوصی برای ربات ارسال یا فوروارد می‌کنند. ربات فایل را در کانال ذخیره‌سازی (`CHANNEL_ID_FOR_SAVE_FILES`) آرشیو کرده، متادیتا را در SQLite ثبت می‌کند و دکمه‌های لینک دانلود را ارسال می‌نماید.
- **بک‌اند استریم بدون ذخیره روی دیسک (`app/back.py`)**: فایل‌ها را مستقیماً از تلگرام در تکه‌های ۳ مگابایتی از طریق `aiohttp` (`GET /download/{file_id}`) استریم می‌کند و با **mTLS** (`app/mtls/fullchain.pem` و `app/mtls/privkey.pem`) ایمن شده است.
- **پشتیبانی از دامنه‌های مختلف تعرفه**: امکان تنظیم پیشوند لینک برای دانلود رایگان (`FREE_PRICE_DOMAIN`)، دانلود نیم‌بها (`HALF_PRICE_DOMAIN`) و دانلود تمام‌بها (`FULL_PRICE_DOMAIN`).
- **محدودیت روزانه و سیستم سکه**: اعمال محدودیت حداکثر حجم فایل (`MAX_FILE_SIZE`، پیش‌فرض ۴۰۰۰ مگابایت) و تعداد فایل روزانه (`MAX_FILE_PER_DAY`، پیش‌فرض ۵ فایل در روز). پس از تکمیل سقف روزانه، به ازای هر فایل ۱ سکه از موجودی کاربر کسر می‌شود.
- **کرون‌جاب‌های خودکار (`aiocron`)**:
  - صفر کردن شمارنده فایل روزانه کاربران (`clear_user_limit`) بر اساس `CLEAR_USER_LIMIT_CRON_EXPRESSION` (پیش‌فرض `0 0 * * *`).
  - حذف خودکار رکورد فایل‌های منقضی‌شده پس از ۲۴ ساعت (`remove_files` مطابق `STOREGE_PERIOD`).
- **جوین اجباری کانال‌ها**: بررسی عضویت کاربران در کانال‌های ثبت‌شده قبل از استفاده از ربات (`check_join`). در صورت سلب دسترسی ادمین ربات از کانال، کانال به‌صورت خودکار حذف شده و به `CREATOR_USER_ID` اطلاع داده می‌شود.
- **سیستم زیرمجموعه‌گیری**: پشتیبانی از لینک دعوت `/start <user_id>` و واریز پاداش (`referral_bonus`) پس از تایید عضویت کاربر دعوت‌شده در کانال‌ها.
- **پنل مدیریت (`/admin`)**:
  - **آمار ربات**: نمایش تعداد کاربران و کانال‌های فعال.
  - **مدیریت ادمین‌ها**: افزودن، حذف و مشاهده لیست ادمین‌ها.
  - **مدیریت کاربران**: بن، آنبن و مشاهده مشخصات کاربر.
  - **بخش ارسال**: ارسال پیام همگانی به تمام کاربران (با مدیریت `FloodWaitError`) یا ارسال پیام به یک کاربر خاص.
  - **مدیریت کانال‌ها**: افزودن کانال جوین اجباری با فوروارد پیام از کانال و حذف کانال‌ها.
  - **تنظیمات پویا**: تغییر متن قوانین، متن راهنما، هدیه استارت، پاداش زیرمجموعه‌گیری و لینک کانال پشتیبانی از داخل ربات.

---

## پشته فناوری

- **ربات و کلاینت تلگرام**: [Telethon](https://github.com/LonamiWebs/Telethon) `1.39.0`
- **سرور استریم وب**: `aiohttp` همراه با `ssl` (mTLS)
- **دیتابیس و مایگریشن**: SQLAlchemy `2.0.40`، SQLite (`database.db`)، Alembic `1.15.2`
- **مدیریت وضعیت**: Redis `5.2.1` (ذخیره مراحل گفتگو برای کاربران و ادمین‌ها)
- **زمان‌بندی و ابزارها**: `aiocron`، `shortuuid`، `pydantic` `2.11.1`

---

## ساختار پروژه

```text
file2link-telegrambot/
├── README.md
├── README.fa.md
├── requirements.txt
└── app/
    ├── alembic/                  # محیط و نسخه‌های مایگریشن Alembic
    ├── alembic.ini               # تنظیمات Alembic
    ├── back.py                   # سرور استریم دانلود aiohttp با mTLS
    ├── bot.py                    # نقطه ورود اجرای ربات تلگرام
    ├── buttons/
    │   ├── commands.py           # دستورات /start و /admin
    │   ├── inline_buttons.py     # کیبوردهای شیشه‌ای پنل ادمین و تایید عضویت
    │   ├── text_buttons.py       # کیبوردهای متنی منو
    │   └── url_buttons.py        # دکمه‌های لینک دانلود و کانال‌ها
    ├── crons/
    │   ├── clear_user_limit_crons.py
    │   └── remove_files_crons.py
    ├── functions/
    │   ├── check_user.py         # بررسی جوین اجباری و زیرمجموعه‌گیری
    │   ├── filters_functions.py  # فیلترهای رویدادهای Telethon
    │   └── step_functions.py     # مدیریت مراحل کاربر در Redis
    ├── handlers/                 # هندلرهای پیام و کالبک Telethon
    ├── images/
    │   └── referral.png          # تصویر بنر زیرمجموعه‌گیری
    ├── models/                   # مدل‌های SQLAlchemy (User, File, Channel, Configs)
    ├── mtls/                     # گواهی و کلید خصوصی mTLS
    └── settings/
        ├── client.py             # راه‌اندازی کلاینت ربات Telethon
        ├── config.py             # ثابت‌ها و مقادیر پیش‌فرض تنظیمات
        ├── database.py           # موتور SQLAlchemy، سشن و داده‌های اولیه
        └── strings.py            # متن‌ها و قالب‌های پیام فارسی
```

---

## راهنمای نصب و راه‌اندازی

### پیش‌نیازها

- پایتون **3.10** یا بالاتر
- سرویس **Redis** فعال روی `127.0.0.1:6379` (دیتابیس `0`)
- دریافت `API_ID` و `API_HASH` و توکن ربات از [@BotFather](https://t.me/BotFather)
- گواهی‌های mTLS (`fullchain.pem` و `privkey.pem`) در مسیر `app/mtls/` برای بک‌اند استریم

### نصب

1. دریافت مخزن:
   ```bash
   git clone https://github.com/Arbabpouri/file2link-telegrambot.git
   cd file2link-telegrambot
   ```

2. ساخت و فعال‌سازی محیط مجازی و نصب وابستگی‌ها:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   pip install aiohttp aiocron shortuuid
   ```
   *(توجه: پکیج‌های `aiohttp`، `aiocron` و `shortuuid` در کد استفاده شده‌اند و باید در کنار `requirements.txt` نصب شوند.)*

3. ایجاد جداول دیتابیس SQLite با Alembic از داخل پوشه `app/`:
   ```bash
   cd app
   alembic upgrade head
   ```

---

## پیکربندی

پیش از اجرا، مقادیر فایل `app/settings/config.py` را متناسب با محیط خود ویرایش کنید:

| متغیر | توضیح | مقدار پیش‌فرض / نمونه |
| --- | --- | --- |
| `SESSION_NAME` | نام فایل سشن Telethon ربات | `"File2Link"` |
| `API_ID` | شناسه API تلگرام از my.telegram.org | `123` |
| `API_HASH` | هش API تلگرام از my.telegram.org | `""` |
| `BOT_TOKEN` | توکن اصلی ربات تلگرام | `""` |
| `DOWNLOADER_BOT_TOKEN` | فیلد پیکربندی توکن ربات دانلودر | `""` |
| `BOT_USERNAME` | یوزرنیم ربات بدون `@` (برای لینک دعوت) | `"LinkkinoBot"` |
| `DEFAULT_ADMINS_USER_ID` | مجموعه شناسه‌های عددی ادمین‌های اولیه | `{2056493966}` |
| `CREATOR_USER_ID` | شناسه عددی سازنده ربات برای اعلان‌های سیستمی | `2056493966` |
| `SUPPORT_USERNAME` | یوزرنیم پشتیبانی بدون `@` | `"Jarrare"` |
| `CREATOR_USERNAME` | یوزرنیم سازنده بدون `@` | `"Jarrare"` |
| `REFERRAL_IMAGE_ADDRESS` | مسیر تصویر بنر زیرمجموعه‌گیری | `"./bot/images/referral.png"` |
| `DEFAULT_SUPPORT_CHANNEL_URL` | لینک پیش‌فرض کانال پشتیبانی | `"t.me/ModernYar"` |
| `DEFAULT_ENTRY_PRIZE` | موجودی اولیه سکه برای کاربران جدید | `10` |
| `DEFAULT_REFERRAL_BONUS` | پاداش سکه به ازای هر دعوت موفق | `2` |
| `MAX_FILE_SIZE` | حداکثر حجم مجاز فایل (مگابایت) | `4000` |
| `MAX_FILE_PER_DAY` | سقف مجاز تبدیل فایل رایگان در روز | `5` |
| `CHANNEL_ID_FOR_SAVE_FILES` | شناسه عددی کانال خصوصی برای آرشیو فایل‌ها | `2513302203` |
| `PORT` | پورت سرور استریم `aiohttp` | `8000` |
| `FREE_PRICE_DOMAIN` | دامنه لینک دانلود رایگان (یا `None`) | `None` |
| `HALF_PRICE_DOMAIN` | دامنه لینک دانلود نیم‌بها | `"https://linktofile.591274.ir.cdn.ir/download/"` |
| `FULL_PRICE_DOMAIN` | دامنه لینک دانلود تمام‌بها | `"https://cdn.short1.sbs/download/"` |
| `STOREGE_PERIOD` | مدت زمان اعتبار لینک نمایش‌داده‌شده (ساعت) | `24` |
| `CLEAR_USER_LIMIT_CRON_EXPRESSION` | عبارت کرون برای ریست سقف روزانه کاربران | `"0 0 * * *"` |

> **نکته:** توکن ربات تنظیم‌شده در `client.start(bot_token=...)` داخل `app/back.py` را نیز بررسی کنید، از تطابق گواهی‌های `app/mtls/fullchain.pem` و `app/mtls/privkey.pem` با پروکسی/CDN خود مطمئن شوید و در صورت اجرا از مسیر `app/` مقدار `REFERRAL_IMAGE_ADDRESS` را با مسیر `images/referral.png` هماهنگ کنید.

---

## نحوه اجرا و استفاده

هر دو سرویس باید از داخل پوشه `app/` اجرا شوند تا ایمپورت‌های نسبی (`settings.*`، `handlers.*`، `database.db` و `./mtls/*`) به‌درستی کار کنند:

1. **اجرای ربات تلگرام:**
   ```bash
   cd app
   python bot.py
   ```
   لاگ‌ها در فایل `app/bot.log` ذخیره می‌شوند.

2. **اجرای سرور استریم دانلود:**
   ```bash
   cd app
   python back.py
   ```
   لاگ‌ها در `app/back.log` ثبت شده و سرور روی `https://127.0.0.1:<PORT>/download/{file_id}` با احراز هویت گواهی کلاینت (mTLS) گوش می‌دهد.

### دستورات و اندپوینت‌ها

- `/start` — ثبت کاربر، بررسی عضویت در کانال‌ها و نمایش منوی اصلی (پشتیبانی از `/start <referrer_id>`).
- `/admin` — باز کردن پنل مدیریت شیشه‌ای (فقط برای کاربران با `is_admin=True`).
- `GET /download/{file_id}` — استریم مستقیم فایل ذخیره‌شده با `FileModel.uuid` از تلگرام.
