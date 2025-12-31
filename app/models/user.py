from sqlalchemy.orm import Mapped , mapped_column
from sqlalchemy.types import Integer ,String , UUID , Boolean , DateTime 
from datetime import datetime
from app.db.base import Base

"""
    UserMaster table  will be used for storing users and for authentication.
"""
class Users(Base):
    __tablename__ = "UserMaster"

    id : Mapped[int] = mapped_column(UUID,primary_key=True)
    email : Mapped[str] = mapped_column(String(100),unique=True, nullable=False,index=True)
    hashed_password: Mapped[str] = mapped_column( String(255), nullable=False)
    first_name : Mapped[str] = mapped_column(String(150))
    last_name : Mapped[str] = mapped_column(String(150))
    is_active : Mapped[bool] = mapped_column(Boolean,default=True)
    created_at : Mapped[datetime] = mapped_column(DateTime, )
