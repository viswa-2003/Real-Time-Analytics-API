import asyncio
import pytest
from src.config.redis_client import get_redis_client

@pytest.fixture(scope="session")
def event_loop():
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()
    
@pytest.fixture(autouse=True)
async def cleanup_redis():
    client = get_redis_client()
    await client.flushdb()
    yield
    await client.flushdb()
    await client.aclose()