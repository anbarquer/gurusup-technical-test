from openai import AsyncOpenAI

from app.agents.base import AgentPort
from app.config import settings
from app.domain.enums import MessageDirection
from app.domain.models import Message

SYSTEM_PROMPT = (
    "You are a helpful customer support assistant. "
    "Be concise and friendly in your responses."
)


class SimpleAgent(AgentPort):
    def __init__(self) -> None:
        self.client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = "gpt-4o-mini"

    async def process_message(self, message: Message, history: list[Message]) -> str:
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]

        for msg in history:
            role = "user" if msg.direction == MessageDirection.INBOUND else "assistant"
            messages.append({"role": role, "content": msg.body})

        messages.append({"role": "user", "content": message.body})

        response = await self.client.chat.completions.create(
            model=self.model,
            messages=messages,
        )

        return response.choices[0].message.content or ""
