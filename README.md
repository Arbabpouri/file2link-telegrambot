🌐 **English** · [فارسی](README.fa.md)

# File2Link Telegram Bot

A Telegram bot and asynchronous HTTP streaming backend built with **Telethon**, **aiohttp**, **SQLAlchemy**, and **Redis** that converts Telegram files into direct, multi-tier (free / Iranian half-price / full-price) download links without storing files on disk.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Telethon](https://img.shields.io/badge/Telethon-1.39.0-26A5E4)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0.40-red)
![Alembic](https://img.shields.io/badge/Alembic-1.15.2-orange)
![Redis](https://img.shields.io/badge/Redis-5.2.1-DC382D)

---

## Features

- **Direct File-to-Link Conversion**: Users send or forward any Telegram document/media (`MessageMediaDocument`) in private chat. The bot forwards/archives it to a private storage channel (`CHANNEL_ID_FOR_SAVE_FILES`), stores metadata in SQLite, and replies with download link buttons.
- **Zero-Disk HTTP Streaming Backend (`app/back.py`)**: Streams files directly from Telegram to the client via `aiohttp` (`GET /download/{file_id}`) in 3 MB chunks, secured with **mutual TLS (mTLS)** (`app/mtls/fullchain.pem` and `app/mtls/privkey.pem`).
- **Multi-Tier Download Domains**: Configurable URL prefixes for free (`FREE_PRICE_DOMAIN`), Iranian half-price domestic traffic (`HALF_PRICE_DOMAIN`), and full-price (`FULL_PRICE_DOMAIN`) CDN/proxy endpoints.
- **Daily Quotas & Coin Balance**: Limits file size (`MAX_FILE_SIZE`, default 4000 MB) and daily free uploads (`MAX_FILE_PER_DAY`, default 5/day). Extra uploads beyond the daily quota deduct 1 coin from the user's balance.
- **Automated Cron Jobs (`aiocron`)**:
  - Resets daily user file counters (`clear_user_limit`) according to `CLEAR_USER_LIMIT_CRON_EXPRESSION` (default `0 0 * * *`).
  - Expires file records older than 24 hours (`remove_files`, matching `STOREGE_PERIOD`).
- **Forced Channel Membership**: Requires users to join configured Telegram channels before using the bot (`check_join`). Automatically cleans up channels and notifies `CREATOR_USER_ID` if the bot loses admin privileges.
- **Referral System**: Tracks `/start <user_id>` invites and awards `referral_bonus` coins once the invited user completes channel verification.
- **Admin Panel (`/admin`)**:
  - **Bot Stats**: Total registered users and active forced-join channels.
  - **Admin Management**: Add, remove, and list administrators.
  - **User Management**: Ban, unban, and view user details (ID, balance, referrals).
  - **Messaging**: Broadcast messages to all users (with `FloodWaitError` handling) or message a specific user by ID.
  - **Channel Management**: Add forced-join channels by forwarding a post, or remove existing channels.
  - **Dynamic Settings**: Update rules text, help text, entry prize, referral bonus, and support channel URL at runtime.

---

## Tech Stack

- **Bot & Telegram MTProto Client**: [Telethon](https://github.com/LonamiWebs/Telethon) `1.39.0`
- **Streaming Web Server**: `aiohttp` with `ssl` (mTLS)
- **Database & Migrations**: SQLAlchemy `2.0.40`, SQLite (`database.db`), Alembic `1.15.2`
- **State Management**: Redis `5.2.1` (multi-step admin & user flows)
- **Scheduling & Utilities**: `aiocron`, `shortuuid`, `pydantic` `2.11.1`

---

## Project Structure

```text
file2link-telegrambot/
├── README.md
├── README.fa.md
├── requirements.txt
└── app/
    ├── alembic/                  # Alembic migration environment & versions
    ├── alembic.ini               # Alembic configuration
    ├── back.py                   # aiohttp streaming download server (mTLS)
    ├── bot.py                    # Bot entrypoint
    ├── buttons/
    │   ├── commands.py           # /start and /admin commands
    │   ├── inline_buttons.py     # Admin & verification inline keyboards
    │   ├── text_buttons.py       # Reply keyboard menus
    │   └── url_buttons.py        # Download link & channel URL buttons
    ├── crons/
    │   ├── clear_user_limit_crons.py
    │   └── remove_files_crons.py
    ├── functions/
    │   ├── check_user.py         # Forced-join & referral verification
    │   ├── filters_functions.py  # Telethon event filters
    │   └── step_functions.py     # Redis-backed conversation steps
    ├── handlers/                 # Telethon message & callback handlers
    ├── images/
    │   └── referral.png          # Referral banner image
    ├── models/                   # SQLAlchemy ORM models (User, File, Channel, Configs)
    ├── mtls/                     # mTLS certificate & private key
    └── settings/
        ├── client.py             # Telethon bot client initialization
        ├── config.py             # Configuration constants & defaults
        ├── database.py           # SQLAlchemy engine, session & seed data
        └── strings.py            # Persian UI strings & message templates
```

---

## Getting Started

### Prerequisites

- Python **3.10+**
- A running **Redis** server on `127.0.0.1:6379` (db `0`)
- Valid Telegram `API_ID`, `API_HASH`, and bot token(s) from [@BotFather](https://t.me/BotFather)
- mTLS certificates (`fullchain.pem` and `privkey.pem`) inside `app/mtls/` for the streaming backend

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Arbabpouri/file2link-telegrambot.git
   cd file2link-telegrambot
   ```

2. Create and activate a virtual environment, then install dependencies:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   pip install aiohttp aiocron shortuuid
   ```
   *(Note: `aiohttp`, `aiocron`, and `shortuuid` are imported in the source code and should be installed alongside `requirements.txt`.)*

3. Initialize the SQLite database schema using Alembic from inside `app/`:
   ```bash
   cd app
   alembic upgrade head
   ```

---

## Configuration

Edit `app/settings/config.py` before starting the bot and backend:

| Key | Description | Default / Example |
| --- | --- | --- |
| `SESSION_NAME` | Telethon session file name for the bot | `"File2Link"` |
| `API_ID` | Telegram API ID from my.telegram.org | `123` |
| `API_HASH` | Telegram API Hash from my.telegram.org | `""` |
| `BOT_TOKEN` | Main Telegram bot token | `""` |
| `DOWNLOADER_BOT_TOKEN` | Downloader bot token config placeholder | `""` |
| `BOT_USERNAME` | Bot username without `@` (used in referral links) | `"LinkkinoBot"` |
| `DEFAULT_ADMINS_USER_ID` | Set of Telegram user IDs seeded as admins | `{2056493966}` |
| `CREATOR_USER_ID` | Creator Telegram user ID for system alerts | `2056493966` |
| `SUPPORT_USERNAME` | Support Telegram username without `@` | `"Jarrare"` |
| `CREATOR_USERNAME` | Creator Telegram username without `@` | `"Jarrare"` |
| `REFERRAL_IMAGE_ADDRESS` | Path to referral banner image | `"./bot/images/referral.png"` |
| `DEFAULT_SUPPORT_CHANNEL_URL` | Default support channel URL | `"t.me/ModernYar"` |
| `DEFAULT_ENTRY_PRIZE` | Initial coin balance for new users | `10` |
| `DEFAULT_REFERRAL_BONUS` | Coins awarded per successful referral | `2` |
| `MAX_FILE_SIZE` | Maximum allowed file size in MB | `4000` |
| `MAX_FILE_PER_DAY` | Free daily file conversion limit per user | `5` |
| `CHANNEL_ID_FOR_SAVE_FILES` | Private channel ID used to archive uploaded files | `2513302203` |
| `PORT` | Port for the `aiohttp` streaming server | `8000` |
| `FREE_PRICE_DOMAIN` | Base URL for free download links (or `None`) | `None` |
| `HALF_PRICE_DOMAIN` | Base URL for Iranian half-price download links | `"https://linktofile.591274.ir.cdn.ir/download/"` |
| `FULL_PRICE_DOMAIN` | Base URL for full-price download links | `"https://cdn.short1.sbs/download/"` |
| `STOREGE_PERIOD` | Link validity period shown to users (hours) | `24` |
| `CLEAR_USER_LIMIT_CRON_EXPRESSION` | Cron expression for resetting daily user limits | `"0 0 * * *"` |

> **Note:** Also review the bot token passed to `client.start(bot_token=...)` in `app/back.py`, ensure `app/mtls/fullchain.pem` and `app/mtls/privkey.pem` match your reverse proxy / CDN mTLS setup, and verify `REFERRAL_IMAGE_ADDRESS` points to `images/referral.png` when running from `app/`.

---

## Usage

Both processes are designed to be run from the `app/` directory so relative imports (`settings.*`, `handlers.*`, `database.db`, `./mtls/*`) resolve properly:

1. **Start the Telegram bot:**
   ```bash
   cd app
   python bot.py
   ```
   Logs are written to `app/bot.log`.

2. **Start the streaming download backend:**
   ```bash
   cd app
   python back.py
   ```
   Logs are written to `app/back.log`, and the server listens on `https://127.0.0.1:<PORT>/download/{file_id}` with mTLS client certificate verification enabled.

### Bot Commands & Endpoints

- `/start` — Register/verify channel membership and open the main menu (supports `/start <referrer_id>`).
- `/admin` — Open the inline administration panel (restricted to users with `is_admin=True`).
- `GET /download/{file_id}` — Streams the archived file matching `FileModel.uuid` directly from Telegram.
