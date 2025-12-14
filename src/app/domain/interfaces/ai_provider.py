from abc import ABC, abstractmethod
from typing import AsyncGenerator

class IAIProvider(ABC):
    """Interface for AI providers that can generate text"""
    
    @abstractmethod
    async def generate_text(self, prompt: str, max_tokens: int = 500) -> str:
        """Generate text based on a prompt"""
        pass
    
    @abstractmethod
    async def stream_text(self, prompt: str) -> AsyncGenerator[str, None]:
        """Stream generated text based on a prompt"""
        pass

