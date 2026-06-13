from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import declarative_base

# Используем SQLite для простоты
DATABASE_URL = "sqlite+aiosqlite:///./store.db"

engine = create_async_engine(DATABASE_URL, echo=True, connect_args={"check_same_thread": False})

AsyncSessionLocal = async_sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)
Base = declarative_base()

async def get_async_session():
    async with AsyncSessionLocal() as session:
        yield session