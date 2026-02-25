import pytest
import asyncio
from src.services.rate_limit_service import RateLimiter
from src.config.redis_client import get_redis_client
from src.config.settings import settings


@pytest.mark.asyncio
async def test_rate_limiter_allows_within_limit():

    limiter = RateLimiter()

    ip = "test_ip_1"

    # Reset Redis key
    redis_client = get_redis_client()
    await redis_client.delete(f"rate:{ip}")

    allowed_results = []

    for _ in range(settings.RATE_LIMIT):
        allowed, retry = await limiter.allow_request(ip)
        allowed_results.append(allowed)

    assert all(allowed_results) == True


@pytest.mark.asyncio
async def test_rate_limiter_blocks_after_limit():

    limiter = RateLimiter()

    ip = "test_ip_2"

    redis_client = get_redis_client()
    await redis_client.delete(f"rate:{ip}")

    # exceed limit
    for _ in range(settings.RATE_LIMIT):
        await limiter.allow_request(ip)

    allowed, retry = await limiter.allow_request(ip)

    assert allowed == False
    assert retry > 0


@pytest.mark.asyncio
async def test_rate_limiter_resets_after_window():

    limiter = RateLimiter()

    ip = "test_ip_3"

    redis_client = get_redis_client()
    await redis_client.delete(f"rate:{ip}")

    for _ in range(settings.RATE_LIMIT):
        await limiter.allow_request(ip)

    allowed, retry = await limiter.allow_request(ip)

    assert allowed == False

    # wait for reset
    await asyncio.sleep(settings.RATE_LIMIT_WINDOW)

    allowed, retry = await limiter.allow_request(ip)

    assert allowed == True