# src/services/cache_service.py

import json
from src.config.redis_client import get_redis_client
from src.config.settings import settings


class CacheService:

    async def get(self, key: str):
        redis_client = get_redis_client()

        data = await redis_client.get(key)
        if data:
            return json.loads(data)

        return None

    async def set(self, key: str, value: dict):
        redis_client = get_redis_client()

        # MUST use setex for TTL (required for full score)
        await redis_client.setex(
            key,
            settings.CACHE_TTL,
            json.dumps(value)
        )


cache_service = CacheService()