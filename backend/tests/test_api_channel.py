from unittest.mock import AsyncMock, MagicMock

import pytest
from bson import ObjectId

from app.channels.api.adapter import APIChannelAdapter
from app.domain.enums import ChannelType, MessageDirection
from app.domain.models import Message
from app.services.message_service import MessageService


class TestAPIChannelAdapter:
    @pytest.fixture
    def adapter(self):
        return APIChannelAdapter()

    async def test_receive_message_creates_inbound_message(self, adapter):
        data = {"body": "Hello", "thread_id": "abc123"}
        message = await adapter.receive_message(data)

        assert message.body == "Hello"
        assert message.thread_id == "abc123"
        assert message.direction == MessageDirection.INBOUND
        assert message.channel_type == ChannelType.API

    async def test_receive_message_without_thread_id(self, adapter):
        data = {"body": "Hello"}
        message = await adapter.receive_message(data)

        assert message.body == "Hello"
        assert message.thread_id == ""

    async def test_send_message_is_noop(self, adapter):
        message = Message(body="response", direction=MessageDirection.OUTBOUND)
        # Should not raise
        await adapter.send_message(message)


class TestMessageService:
    @pytest.fixture
    def service(self, mock_db, mock_channel, mock_agent):
        return MessageService(channel=mock_channel, agent=mock_agent)

    @pytest.fixture(autouse=True)
    def setup_mocks(self, mock_db, mock_channel, sample_inbound_message):
        """Configure standard mock behavior."""
        mock_channel.receive_message = AsyncMock(return_value=sample_inbound_message)
        mock_channel.send_message = AsyncMock()

        # Thread does not exist -> insert new one
        mock_db.threads.find_one = AsyncMock(return_value=None)
        inserted_id = ObjectId()
        mock_db.threads.insert_one = AsyncMock(
            return_value=MagicMock(inserted_id=inserted_id)
        )
        mock_db.threads.update_one = AsyncMock()

        # Messages collection
        mock_db.messages.insert_one = AsyncMock()

        # History cursor
        cursor_mock = MagicMock()
        cursor_mock.sort = MagicMock(return_value=cursor_mock)
        cursor_mock.to_list = AsyncMock(return_value=[])
        mock_db.messages.find = MagicMock(return_value=cursor_mock)

        self._inserted_id = inserted_id

    async def test_handle_message_creates_thread(self, service, mock_db):
        result = await service.handle_message({"body": "Hello"})

        assert result["thread_id"] == str(self._inserted_id)
        assert result["reply"] == "Hello! How can I help you?"
        mock_db.threads.insert_one.assert_awaited_once()

    async def test_handle_message_stores_messages(self, service, mock_db):
        await service.handle_message({"body": "Hello"})

        # Two messages stored: inbound + outbound
        assert mock_db.messages.insert_one.await_count == 2

    async def test_handle_message_updates_thread(self, service, mock_db):
        await service.handle_message({"body": "Hello"})

        mock_db.threads.update_one.assert_awaited_once()

    async def test_handle_message_calls_agent(self, service, mock_agent):
        await service.handle_message({"body": "Hello"})

        mock_agent.process_message.assert_awaited_once()

    async def test_handle_message_sends_outbound(self, service, mock_channel):
        await service.handle_message({"body": "Hello"})

        mock_channel.send_message.assert_awaited_once()
        sent_message = mock_channel.send_message.call_args[0][0]
        assert sent_message.direction == MessageDirection.OUTBOUND
        assert sent_message.body == "Hello! How can I help you?"
