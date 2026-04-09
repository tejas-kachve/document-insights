from ..database import redis_client

def check_user_limit(user_id:str):
    key=f"user_active_jobs:{user_id}"
    count=redis_client.get(key)
    if count and int(count)>=3:
        return False
    redis_client.incr(key)
    redis_client.expire(key,3600)
    return True

def decrease_user_jobs(user_id:str):
    key=f"user_active_jobs:{user_id}"
    redis_client.decr(key)
