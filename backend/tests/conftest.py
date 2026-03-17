from unittest.mock import AsyncMock, MagicMock

import pytest

from app.channels.api.adapter import APIChannelAdapter
from app.domain.enums import ChannelType, MessageDirection
from app.domain.models import Message


@pytest.fixture
def mock_db(monkeypatch):
    """Mock the database module to avoid needing a real MongoDB connection."""
    db = MagicMock()
    monkeypatch.setattr("app.services.message_service.get_db", lambda: db)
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
