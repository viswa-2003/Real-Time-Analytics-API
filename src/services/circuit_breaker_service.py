# src/services/circuit_breaker_service.py

import time
import asyncio
from enum import Enum
from src.config.settings import settings


class CircuitBreakerOpenError(Exception):
    """Raised when circuit is open and requests are blocked."""
    pass


class State(Enum):
    CLOSED = "closed"
    OPEN = "open"
    HALF_OPEN = "half_open"


class CircuitBreaker:

    def __init__(self):
        self.state = State.CLOSED
        self.failure_count = 0
        self.last_failure = None
        self._lock = asyncio.Lock()  # protects state changes

    async def call(self, func):

        async with self._lock:

            # ========================
            # OPEN STATE
            # ========================
            if self.state == State.OPEN:
                if time.time() - self.last_failure > settings.CB_RESET_TIMEOUT:
                    self.state = State.HALF_OPEN
                else:
                    raise CircuitBreakerOpenError("Circuit is open")

            # ========================
            # HALF_OPEN STATE
            # ========================
            if self.state == State.HALF_OPEN:
                try:
                    result = await func()

                    # Success → close circuit
                    self.failure_count = 0
                    self.state = State.CLOSED

                    return result

                except Exception:
                    # Failure → reopen circuit
                    self.failure_count += 1
                    self.last_failure = time.time()
                    self.state = State.OPEN

                    raise CircuitBreakerOpenError("Half-open test failed")

            # ========================
            # CLOSED STATE
            # ========================
            try:
                result = await func()

                self.failure_count = 0
                return result

            except Exception:
                self.failure_count += 1
                self.last_failure = time.time()

                if self.failure_count >= settings.CB_FAILURE_THRESHOLD:
                    self.state = State.OPEN

                raise


# Create global instance
circuit_breaker = CircuitBreaker()