# region imports

from aiocron import crontab
from sqlalchemy import update
from bot.settings.config import CLEAR_USER_LIMIT_CRON_EXPRESSION
from bot.settings.database import SessionLocal, UserModel

# endregion



# region crons

@crontab(spec=CLEAR_USER_LIMIT_CRON_EXPRESSION)
async def clear_user_limit() -> None:
    
    with SessionLocal() as session:
        try:
            session.execute(update(UserModel).where(UserModel.file_count_today != 0).values(file_count_today=0))
            session.commit()
        
        except Exception as e:
            print("error in clear_user_limit: ", e)
            session.rollback()

# endregion