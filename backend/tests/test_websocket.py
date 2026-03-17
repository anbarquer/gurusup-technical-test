# -*- coding: utf-8 -*-

import pytest
from app.main import app
from fastapi.testclient import TestClient


@pytest.fixture
def client():
    return TestClient(app)


def test_websocket_chat(client, monkeypatch):
    VALID_ID = "507f1f77bcf86cd799439011"

    async def mock_handle_message(self, data):
        await self.channel.send_message(
            type("Msg", (), {
                "id": VALID_ID,
                "body": "HELLO",
                "direction": type("Dir", (), {"value": "outbound"})(),
                "created_at": __import__("datetime").datetime.now(),
                "thread_id": VALID_ID
            })()
        )
        return {"thread_id": VALID_ID, "reply": "HELLO"}

    monkeypatch.setattr(
        "app.services.message_service.MessageService.handle_message",
        mock_handle_message,
    )

    with client.websocket_connect("/ws/chat") as ws:
        ws.send_json({
            "content": "hello",
            "thread_id": None
        })

        data = ws.receive_json()

        assert "message" in data
        assert data["message"]["body"] == "HELLO"
