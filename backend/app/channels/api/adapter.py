from app.channels.base import ChannelPort
from app.domain.enums import ChannelType, MessageDirection
from app.domain.models import Message


class APIChannelAdapter(ChannelPort):
    async def receive_message(self, data: dict) -> Message:
        return Message(
            body=data["body"],
            thread_id=data.get("thread_id", ""),
            direction=MessageDirection.INBOUND,
            channel_type=ChannelType.API,
        )

    async def send_message(self, message: Message) -> None:
        # No-op for API channel — response is returned in HTTP body
        pass
