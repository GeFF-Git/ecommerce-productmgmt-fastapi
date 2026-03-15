from typing import AsyncGenerator
from fastapi import Depends
from src.app.infrastructure.db.session import async_session_maker
from src.app.infrastructure.db.uow import UnitOfWork
from src.app.domain.interfaces.ai_provider import IAIProvider
from src.app.infrastructure.ai.providers import OpenAIProvider, MockAIProvider
# Import the new provider
from src.app.infrastructure.ai.langgraph_providers import LangGraphProvider
from src.app.core.config import settings

async def get_uow() -> AsyncGenerator[UnitOfWork, None]:
    async with async_session_maker() as session:
        yield UnitOfWork(session)

def get_ai_provider() -> IAIProvider:
    if settings.AI_PROVIDER == "openai":
        return OpenAIProvider()
    # elif settings.AI_PROVIDER == "local":
    #     return LocalAIProvider()
    elif settings.AI_PROVIDER == "langgraph":
        return LangGraphProvider()  # <-- New wiring
    return MockAIProvider()