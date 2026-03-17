from datetime import UTC, datetime
from typing import Any

from pydantic import BaseModel, Field

from app.domain.enums import ChannelType, MessageDirection


class BaseDocument(BaseModel):
    id: str | None = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

    def to_bson(self) -> dict[str, Any]:
        data = self.model_dump(exclude={"id"})
        if self.id is not None:
            data["_id"] = self.id
        return data


class Message(BaseDocument):
    thread_id: str = ""
    body: str = ""
    direction: MessageDirection = MessageDirection.INBOUND
    channel_type: ChannelType = ChannelType.API
    agent_id: str | None = None


class Thread(BaseDocument):
    channel_type: ChannelType = ChannelType.API
    updated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    messages_count: int = 0
    last_message_body: str | None = None
    last_message_at: datetime | None = None
