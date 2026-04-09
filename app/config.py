from decouple import config

MONGO_URL = config("MONGO_URL")
REDIS_URL = config("REDIS_URL")
DB_NAME = config("DB_NAME")
