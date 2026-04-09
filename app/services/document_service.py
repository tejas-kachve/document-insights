from datetime import datetime
from ..database import documents_collection,redis_client
import hashlib


def hash_content(content:str)->str:
    return hashlib.sha256(content.encode()).hexdigest()

def create_document(data):
    content_hash=hash_content(data.content)
    cache_key=f"summary:{data.user_id}:{content_hash}"
    cached=redis_client.get(cache_key)
    if cached:
        return {
            "document_id":None,
            "status":"completed",
            "summary":cached
        }
    doc={
        "user_id":data.user_id,
        "title":data.title,
        "content":data.content,
        "content_hash":content_hash,
        "status":"queued",
        "summary":None,
        "created_at":datetime.utcnow()
    }
    result=documents_collection.insert_one(doc)
    return {
        "document_id":str(result.inserted_id),
        "status":"queued"
    }
