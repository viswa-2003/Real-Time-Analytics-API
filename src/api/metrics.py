from fastapi import APIRouter, Request, HTTPException, status
from src.models.metric_model import Metric
from src.services.metrics_service import add_metric, get_summary
from src.services.cache_service import cache_service
from src.services.rate_limit_service import rate_limiter
from src.services.external_service import external_call
from src.services.circuit_breaker_service import circuit_breaker, CircuitBreakerOpenError

router = APIRouter()


# ==============================
# POST /metrics
# ==============================
@router.post("/metrics", status_code=status.HTTP_201_CREATED)
async def create_metric(metric: Metric, request: Request):

    ip = request.client.host

    allowed, retry = await rate_limiter.allow_request(ip)

    if not allowed:
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Rate limit exceeded",
            headers={"Retry-After": str(retry)}
        )

    add_metric(metric)

    return {"message": "created"}


# ==============================
# GET /metrics/summary
# ==============================
@router.get("/metrics/summary")
async def summary(type: str, period: str):

    key = f"summary:{type}:{period}"

    # Try cache first
    cached = await cache_service.get(key)
    if cached:
        return cached

    # Compute summary
    average, count = get_summary(type, period)

    response = {
        "type": type,
        "period": period,
        "average": average,
        "count": count
    }

    # Store in Redis with TTL
    await cache_service.set(key, response)

    return response


# ==============================
# GET /external
# ==============================
@router.get("/external")
async def external():
    try:
        return await circuit_breaker.call(external_call)

    except CircuitBreakerOpenError:
        return {
            "external_source": "fallback",
            "reason": "Service temporarily unavailable (circuit open)"
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="External service failed"
        )