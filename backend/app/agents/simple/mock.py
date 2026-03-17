# -*- coding: utf-8 -*-


from app.agents.base import AgentPort
from app.config import settings
from app.domain.enums import MessageDirection
from app.domain.models import Message


class MockAgent(AgentPort):
    async def process_message(self, inbound: Message, history: list[Message]) -> str:
        return "HELLO"
