from typing import TYPE_CHECKING
from sqlalchemy.orm import Mapped, relationship, mapped_column
from sqlalchemy import ForeignKey, DateTime, func
from bot.settings.database import Base

if TYPE_CHECKING:
    from bot.models.user_model import UserModel

class FileModel(Base):
    __tablename__ = "files"
    uuid: Mapped[str] = mapped_column(unique=True)
    file_name: Mapped[str]
    mime_type: Mapped[str]
    size: Mapped[float]
    time_created: Mapped[DateTime] = mapped_column(DateTime(timezone=True), default=func.now())
    save_in_channel_id: Mapped[int]
    save_message_id: Mapped[int]
    uploaded_by: Mapped[int] = mapped_column(ForeignKey("users.user_id"))
    user: Mapped["UserModel"] = relationship(back_populates="files")
    