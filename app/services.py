from datetime import datetime
import hashlib
from bson import ObjectId
from .database import documents_collection, redis_client


def hash_content(content: str) -> str:
    return hashlib.sha256(content.encode()).hexdigest()


def create_document(data):

    content_hash = hash_content(data.content)

    doc = {
        "user_id": data.user_id,
        "title": data.title,
        "content": data.content,
        "content_hash": content_hash,
        "status": "queued",
        "summary": None,
        "created_at": datetime.utcnow()
    }

    result = documents_collection.insert_one(doc)

    # enqueue job in redis
    redis_client.lpush("document_queue", str(result.inserted_id))

    return {
        "document_id": str(result.inserted_id),
        "status": "queued"
    }


def get_document(document_id: str):

    doc = documents_collection.find_one({"_id": ObjectId(document_id)})

    if not doc:
        return None

    return {
        "status": doc["status"],
        "summary": doc.get("summary")
    }