from abc import ABC, abstractmethod

from app.domain.models import Message


class AgentPort(ABC):
    @abstractmethod
    async def process_message(self, message: Message, history: list[Message]) -> str:
        """Process an inbound message and return a response string."""
        ...
