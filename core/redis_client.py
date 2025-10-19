from functools import lru_cache

from django.conf import settings
from redis_om import get_redis_connection


@lru_cache(maxsize=1)
def get_om_connection():
    redis_url = settings.REDIS_URL
    print(redis_url)
    return get_redis_connection(url=redis_url, decode_responses=True)
