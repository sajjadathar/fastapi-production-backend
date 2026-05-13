from unittest import result

from sqlalchemy import engine_from_config
from sqlmodel import Session, create_engine, text, SQLModel
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine
from src.config import Config
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.orm import sessionmaker



# engine = AsyncEngine(
#     create_engine(
#         url=Config.DATABASE_URL,
#         echo=True
#     )
# )

engine = create_async_engine(
   url= Config.DATABASE_URL
)

async def init_db():
    async with engine.begin() as conn:

        await conn.run_sync(SQLModel.metadata.create_all)

async def get_session()->AsyncSession:
    
    Session = sessionmaker(
        bind=engine,
        class_=AsyncSession,
        expire_on_commit=False
    )
    async with Session() as session:
        yield session