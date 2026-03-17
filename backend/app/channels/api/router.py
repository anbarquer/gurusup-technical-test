# -*- coding: utf-8 -*-

from fastapi import APIRouter
from pydantic import BaseModel

from app.agents.simple.agent import SimpleAgent
from app.agents.simple.mock import MockAgent

from app.channels.api.adapter import APIChannelAdapter
from app.services.message_service import MessageService

router = APIRouter(prefix="/api/channels/api", tags=["API Channel"])

channel = APIChannelAdapter()
agent = MockAgent()
service = MessageService(channel=channel, agent=agent)


class SendMessageRequest(BaseModel):
    body: str
    thread_id: str | None = None


@router.post("/messages")
async def send_message(request: SendMessageRequest):
    data = {"body": request.body}
    if request.thread_id:
        data["thread_id"] = request.thread_id
    result = await service.handle_message(data)
    return result
