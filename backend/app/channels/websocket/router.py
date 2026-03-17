# -*- coding: utf-8 -*-

from app.agents.simple.mock import MockAgent
from app.channels.websocket.adapter import WebSocketChannelAdapter
from app.servoces.message_service import MessageService
from fastapi import APIRouter, WebSocket

router = APIRouter(prefix="/ws", tags=["WebSocket Channel"])


@router.websocket("/chat")
async def websocket_chat(websocket: WebSocket):
    adapter = WebSocketChannelAdapter(websocket)
    await adapter.connect()

    agent = MockAgent()
    service = MessageService(channel=adapter, agent=agent)

    try:
        while True:
            data = await websocket.receive_json()
            await service.handle_message(data)

    except Exception as e:
        print("WebSocket error:", e)
        await websocket.close()
