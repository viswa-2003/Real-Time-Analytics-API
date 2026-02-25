import pytest
from src.services.cache_service import cache_service
from src.config.redis_client import get_redis_client



@pytest.mark.asyncio
async def test_cache_set_and_get():

    key = "test_cache_key"

    data = {"value": 123}

    redis_client = get_redis_client()
    await redis_client.delete(key)

    await cache_service.set(key, data)

    cached = await cache_service.get(key)

    assert cached == data


@pytest.mark.asyncio
async def test_cache_returns_none_if_not_exists():

    key = "non_existing_key"

    redis_client = get_redis_client()
    await redis_client.delete(key)

    cached = await cache_service.get(key)

    assert cached == None


@pytest.mark.asyncio
async def test_cache_expires():

    key = "expire_key"

    data = {"value": 999}

    await cache_service.set(key, data)

    redis_client = get_redis_client()
    await redis_client.expire(key, 1)

    import asyncio
    await asyncio.sleep(2)

    cached = await cache_service.get(key)

    assert cached == None