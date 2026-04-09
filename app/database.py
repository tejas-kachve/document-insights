from pymongo import MongoClient
import redis
from .config import MONGO_URL,REDIS_URL,DB_NAME

mongo_client = MongoClient(MONGO_URL)
db = mongo_client[DB_NAME]

documents_collection = db.documents

documents_collection.create_index([("user_id", 1), ("status", 1)])
documents_collection.create_index("content_hash")
documents_collection.create_index("created_at")

redis_client = redis.Redis.from_url(REDIS_URL,decode_responses=True)