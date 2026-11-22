from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import Session, DeclarativeBase
from ...core.config import settings

engine = create_async_engine(
    url=settings.DB_URL_asyncpg,
    echo=True
)

async_session = async_sessionmaker(engine, expire_on_commit=False)

async def get_session():
    async with async_session() as session:
        yield session
        
class Base(DeclarativeBase):
    pass

