from bson import ObjectId
from fastapi import APIRouter, HTTPException

from app.database import get_db

router = APIRouter(prefix="/api/threads", tags=["Threads"])


@router.get("")
async def list_threads():
    db = get_db()
    cursor = db.threads.find().sort("updated_at", -1)
    docs = await cursor.to_list(length=100)
    return [
        {
            "id": str(doc["_id"]),
            "channel_type": doc["channel_type"],
            "messages_count": doc.get("messages_count", 0),
            "last_message_body": doc.get("last_message_body"),
            "last_message_at": doc.get("last_message_at"),
            "created_at": doc["created_at"],
            "updated_at": doc["updated_at"],
        }
        for doc in docs
    ]


@router.get("/{thread_id}")
async def get_thread(thread_id: str):
    db = get_db()

    thread_doc = await db.threads.find_one({"_id": ObjectId(thread_id)})
    if not thread_doc:
        raise HTTPException(status_code=404, detail="Thread not found")

    cursor = db.messages.find({"thread_id": thread_id}).sort("created_at", 1)
    messages = await cursor.to_list(length=200)

    return {
        "id": str(thread_doc["_id"]),
        "channel_type": thread_doc["channel_type"],
        "messages_count": thread_doc.get("messages_count", 0),
        "created_at": thread_doc["created_at"],
        "updated_at": thread_doc["updated_at"],
        "messages": [
            {
                "id": str(msg["_id"]),
                "thread_id": msg["thread_id"],
                "body": msg["body"],
                "direction": msg["direction"],
                "channel_type": msg["channel_type"],
                "created_at": msg["created_at"],
                "agent_id": msg.get("agent_id"),
            }
            for msg in messages
        ],
    }
