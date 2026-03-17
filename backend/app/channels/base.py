from abc import ABC, abstractmethod

from app.domain.models import Message


class ChannelPort(ABC):
    @abstractmethod
    async def receive_message(self, data: dict) -> Message:
        """Parse incoming data into a domain Message."""
        ...

    @abstractmethod
    async def send_message(self, message: Message) -> None:
        """Deliver an outbound message through this channel."""
        ...
