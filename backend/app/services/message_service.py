# -*- coding: utf-8 -*-

from datetime import UTC, datetime

from app.agents.base import AgentPort
from app.channels.base import ChannelPort
from app.database import get_db
from app.domain.enums import MessageDirection
from app.domain.models import Message
from bson import ObjectId


class MessageService:
    def __init__(self, channel: ChannelPort, agent: AgentPort) -> None:
        self.channel = channel
        self.agent = agent

    async def handle_message(self, data: dict) -> dict:
        db = get_db()

        # 1. Parse inbound message via channel adapter
        inbound = await self.channel.receive_message(data)

        # 2. Find or create thread
        if inbound.thread_id:
            thread_doc = await db.threads.find_one({"_id": ObjectId(inbound.thread_id)})
        else:
            thread_doc = None

        if thread_doc is None:
            thread_result = await db.threads.insert_one({
                "channel_type": inbound.channel_type.value,
                "created_at": datetime.now(UTC),
                "updated_at": datetime.now(UTC),
                "messages_count": 0,
                "last_message_body": None,
                "last_message_at": None,
            })
            thread_id = str(thread_result.inserted_id)
        else:
            thread_id = str(thread_doc["_id"])

        inbound.thread_id = thread_id

        # 3. Store inbound message
        inbound_doc = inbound.to_bson()
        inbound_doc["thread_id"] = thread_id
        await db.messages.insert_one(inbound_doc)

        # 4. Load message history
        cursor = db.messages.find({"thread_id": thread_id}).sort("created_at", 1)
        history_docs = await cursor.to_list(length=50)
        history = [
            Message(
                id=str(doc["_id"]),
                thread_id=doc["thread_id"],
                body=doc["body"],
                direction=doc["direction"],
                channel_type=doc["channel_type"],
                created_at=doc["created_at"],
            )
            for doc in history_docs
        ]

        # 5. Get agent response
        response_text = await self.agent.process_message(inbound, history)

        # 6. Create and store outbound message
        outbound = Message(
            thread_id=thread_id,
            body=response_text,
            direction=MessageDirection.OUTBOUND,
            channel_type=inbound.channel_type,
            agent_id="simple-agent",
        )
        outbound_doc = outbound.to_bson()
        outbound_doc["thread_id"] = thread_id
        await db.messages.insert_one(outbound_doc)

        # 7. Update thread metadata
        now = datetime.now(UTC)
        await db.threads.update_one(
            {"_id": ObjectId(thread_id)},
            {
                "$set": {
                    "updated_at": now,
                    "last_message_body": response_text,
                    "last_message_at": now,
                },
                "$inc": {"messages_count": 2},
            },
        )

        # 8. Send outbound via channel
        await self.channel.send_message(outbound)

        return {"thread_id": thread_id, "reply": response_text}
