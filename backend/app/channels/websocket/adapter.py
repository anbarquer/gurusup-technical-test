# -*- coding: utf-8 -*-

from app.domain.enums import MessageDirection, ChannelType
from app.domain.models import Message
from app.simple.base import ChannelPort
from fastapi import WebSocket


class WebSocketChannelAdapter(ChannelPort):
    def __init__(self, websocket: WebSocket):
        self.websocket = websocket

    async def connect(self):
        await self.websocket.accept()

    async def receive_message(self, data: dict) -> Message:
        return Message(
            body=data["content"],
            thread_id=data.get("thread_id"),
            direction=MessageDirection.INBOUND,
            channel_type=ChannelType.WEBSOCKET,
        )

    async def send_message(self, message: Message) -> None:
        await self.websocket.send_json({
            "thread_id": message.thread_id,
            "reply": message.body,
            "message": {
                "id": str(message.id),
                "body": message.body,
                "direction": message.direction.value,
                "created_at": message.created_at.isoformat(),
            }
        })
