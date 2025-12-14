from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from src.app.core.config import settings
from src.app.infrastructure.db.base import Base

# echo=True will log SQL queries to console for debugging
engine = create_async_engine(settings.SQLALCHEMY_DATABASE_URI, echo=True)
async_session_maker = async_sessionmaker(engine, expire_on_commit=False)