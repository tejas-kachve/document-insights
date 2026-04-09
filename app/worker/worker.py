import time
import random
from datetime import datetime
from app.database import documents,redis_client
from app.services.rate_limit_service import decrease_user_jobs

CACHE_TTL=3600

def generate_summary(content):
    return content[:150]+"..."

def worker_loop():
    print("Worker started...")
    while True:
        doc=documents.find_one_and_update(
            {"status":"queued"},
            {"$set":{"status":"processing"}}
        )
        if not doc:
            time.sleep(3)
            continue
        time.sleep(random.randint(10,30))
        if random.random()<0.1:
            documents.update_one(
                {"_id":doc["_id"]},
                {"$set":{"status":"failed"}}
            )
        else:
            summary=generate_summary(doc["content"])
            documents.update_one(
                {"_id":doc["_id"]},
                {"$set":{
                    "status":"completed",
                    "summary":summary,
                    "updated_at":datetime.utcnow()
                }}
            )
            cache_key=f"summary:{doc['user_id']}:{doc['content_hash']}"
            redis_client.setex(cache_key,CACHE_TTL,summary)
        decrease_user_jobs(doc["user_id"])

if __name__=="__main__":
    worker_loop()
