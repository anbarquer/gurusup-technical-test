# -*- coding: utf-8 -*-

from unittest.mock import AsyncMock, MagicMock

import pytest
from app.channels.api.adapter import APIChannelAdapter
from app.domain.enums import ChannelType, MessageDirection
from app.domain.models import Message


@pytest.fixture
def mock_db(monkeypatch):
    db = MagicMock()
    db.threads.find_one = AsyncMock(return_value=None)
    db.threads.insert_one = AsyncMock(
        return_value=MagicMock(inserted_id="507f1f77bcf86cd799439011")
    )
    db.threads.update_one = AsyncMock()
    db.messages.insert_one = AsyncMock()
    mock_cursor = MagicMock()
    mock_cursor.sort.return_value = mock_cursor
    mock_cursor.to_list = AsyncMock(return_value=[])

    db.messages.find = MagicMock(return_value=mock_cursor)
    monkeypatch.setattr(
        "app.services.message_service.get_db",
        lambda: db,
    )

    return db


@pytest.fixture
def mock_channel():
    return AsyncMock(spec=APIChannelAdapter)


@pytest.fixture
def mock_agent():
    agent = AsyncMock()
    agent.process_message = AsyncMock(return_value="Hello! How can I help you?")
    return agent


@pytest.fixture
def sample_inbound_message():
    return Message(
        thread_id="",
        body="Hello",
        direction=MessageDirection.INBOUND,
        channel_type=ChannelType.API,
    )
