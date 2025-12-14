from src.app.domain.interfaces.ai_provider import IAIProvider
import openai
from src.app.core.config import settings

class OpenAIProvider(IAIProvider):
    def __init__(self):
        self.client = openai.AsyncOpenAI(api_key=settings.OPENAI_API_KEY)

    async def generate_text(self, prompt: str, max_tokens: int = 500) -> str:
        response = await self.client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=max_tokens
        )
        return response.choices[0].message.content or ""

    async def stream_text(self, prompt: str):
        stream = await self.client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            stream=True
        )
        async for chunk in stream:
            if chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content

class MockAIProvider(IAIProvider):
    async def generate_text(self, prompt: str, max_tokens: int = 500) -> str:
        return f"[MOCK] Generated content for: {prompt[:20]}..."

    async def stream_text(self, prompt: str):
        words = ["This", " is", " a", " mock", " stream", "."]
        for word in words:
            yield word