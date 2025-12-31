from sqlalchemy.ext.asyncio import create_async_engine , AsyncSession
from sqlalchemy.orm import sessionmaker 
from typing import AsyncGenerator
import dotenv
import os

dotenv.load_dotenv()

DB_URL = os.getenv("DATABASE_URL")

engine = create_async_engine(DB_URL ,echo=True)

LocalSession = sessionmaker(
    engine=engine,
    class_=AsyncSession ,
    expire_on_commit=False
)

async def get_db() -> AsyncGenerator[AsyncSession , None]:
    async with LocalSession() as session:
        yield session