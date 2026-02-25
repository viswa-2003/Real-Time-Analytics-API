import pytest
import asyncio
from src.services.circuit_breaker_service import CircuitBreaker, State


async def success_func():
    return {"success": True}


async def fail_func():
    raise Exception("failure")


@pytest.mark.asyncio
async def test_circuit_breaker_closed_state():

    cb = CircuitBreaker()

    result = await cb.call(success_func)

    assert result["success"] == True

    assert cb.state == State.CLOSED


@pytest.mark.asyncio
async def test_circuit_breaker_opens_after_failures():

    cb = CircuitBreaker()

    for _ in range(3):
        await cb.call(fail_func)

    assert cb.state == State.OPEN


@pytest.mark.asyncio
async def test_circuit_breaker_returns_fallback_when_open():

    cb = CircuitBreaker()

    for _ in range(3):
        await cb.call(fail_func)

    result = await cb.call(success_func)

    assert result["fallback"] == True


@pytest.mark.asyncio
async def test_circuit_breaker_half_open_recovery():

    cb = CircuitBreaker()

    for _ in range(3):
        await cb.call(fail_func)

    assert cb.state == State.OPEN

    # simulate wait
    await asyncio.sleep(11)

    result = await cb.call(success_func)

    assert result["success"] == True

    assert cb.state == State.CLOSED