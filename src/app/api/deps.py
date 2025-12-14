from typing import AsyncGenerator
from fastapi import Depends
from src.app.infrastructure.db.session import async_session_maker
from src.app.infrastructure.db.uow import UnitOfWork
from src.app.domain.interfaces.ai_provider import IAIProvider
from src.app.infrastructure.ai.providers import OpenAIProvider, MockAIProvider
from src.app.core.config import settings

async def get_uow() -> AsyncGenerator[UnitOfWork, None]:
    # Async generator to yield UnitOfWork instances
    # Each request gets its own UnitOfWork instance
    # This allows for transactional boundaries and resource management
    # yield is used to return the UnitOfWork instance to the caller
    async with async_session_maker() as session:
        yield UnitOfWork(session)

def get_ai_provider() -> IAIProvider:
    if settings.AI_PROVIDER == "openai":
        return OpenAIProvider()
    return MockAIProvider()