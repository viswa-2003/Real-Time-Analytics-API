from src.config.redis_client import get_redis_client
from src.config.settings import settings

class RateLimiter:

    async def allow_request(self, ip):
        redis_client = get_redis_client()

        key = f"rate:{ip}"

        count = await redis_client.incr(key)

        if count == 1:
            await redis_client.expire(key, settings.RATE_LIMIT_WINDOW)

        if count > settings.RATE_LIMIT:
            ttl = await redis_client.ttl(key)
            return False, ttl

        return True, None

rate_limiter = RateLimiter()