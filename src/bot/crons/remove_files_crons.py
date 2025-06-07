# region imports

from aiocron import crontab
from sqlalchemy import delete
from datetime import datetime, timedelta
from bot.settings.database import SessionLocal, FileModel

# endregion




# region crons

@crontab(spec="* * * * *")
async def remove_files() -> None:
    
    with SessionLocal() as session:
        
        try:
            cutoff_time = datetime.now() - timedelta(hours=24)
            session.execute(delete(FileModel).where(FileModel.time_created <= cutoff_time))
            session.commit()
        
        except Exception as e:
            print("error in remove_files : ", e)
            session.rollback()

# endregion