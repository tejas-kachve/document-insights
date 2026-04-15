from pymongo import MongoClient
import redis
import os
from decouple import config

MONGO_URL = config("MONGO_URL")
REDIS_URL = config("REDIS_URL")

mongo_client = MongoClient(MONGO_URL)
db = mongo_client["document_db"]

documents_collection = db["documents"]

redis_client = redis.Redis.from_url(REDIS_URL, decode_responses=True)