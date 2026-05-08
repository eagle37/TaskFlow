import redis
import json
from app.config.settings import get_config

config = get_config()

_redis_client = None


def get_redis():
    global _redis_client
    if _redis_client is None:
        _redis_client = redis.Redis(
            host=config.REDIS_HOST,
            port=config.REDIS_PORT,
            db=config.REDIS_DB,
            password=config.REDIS_PASSWORD,
            decode_responses=True,
        )
    return _redis_client


def cache_set(key, value, ttl=None):
    try:
        client = get_redis()
        ttl = ttl or config.CACHE_TTL
        client.setex(key, ttl, json.dumps(value))
    except Exception:
        pass


def cache_get(key):
    try:
        client = get_redis()
        data = client.get(key)
        if data:
            return json.loads(data)
        return None
    except Exception:
        return None


def cache_delete(key):
    try:
        client = get_redis()
        client.delete(key)
    except Exception:
        pass


def cache_delete_pattern(pattern):
    try:
        client = get_redis()
        keys = client.keys(pattern)
        if keys:
            client.delete(*keys)
    except Exception:
        pass
