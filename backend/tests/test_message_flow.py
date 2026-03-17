# -*- coding: utf-8 -*-

import pytest
from app.agents.simple.mock import MockAgent
from app.channels.api.adapter import APIChannelAdapter
from app.domain.enums import MessageDirection, ChannelType
from app.domain.models import Message
from app.services.message_service import MessageService


@pytest.mark.asyncio
async def test_message_flow(mock_db, mock_channel, mock_agent):
    from app.services.message_service import MessageService

    service = MessageService(channel=mock_channel, agent=mock_agent)

    mock_channel.receive_message.return_value = Message(
        thread_id="507f1f77bcf86cd799439011",
        body="hello",
        direction=MessageDirection.INBOUND,
        channel_type=ChannelType.API,
    )

    result = await service.handle_message({"body": "hello"})

    assert "thread_id" in result
