Real-Time Analytics API
Resilient Backend with Redis Caching, Rate Limiting, and Circuit Breaker

📌 Overview
This project implements a resilient backend API for a simulated real-time analytics service. It demonstrates production-grade patterns including:

Redis-backed read-through caching

IP-based rate limiting

Circuit breaker pattern for fault tolerance

Docker containerization with health checks

Automated testing

The system is designed to handle load, prevent abuse, and gracefully degrade during external failures.

🏗 Architecture Overview
Components
FastAPI Application

Redis (Caching + Rate Limiting)

Simulated External Service

Circuit Breaker Layer

Design Principles
Separation of concerns (API, Services, Config)

Environment-based configuration

Stateless API with Redis for distributed resilience

Async-safe circuit breaker with locking

🚀 Getting Started
Prerequisites
Docker

Docker Compose

🐳 Run with Docker
Bash

docker-compose down -v
docker-compose up --build
Application will be available at:

Code

http://localhost:8000
Swagger docs:

Code

http://localhost:8000/docs
🩺 Health Check
Bash

curl http://localhost:8000/health
Expected response:

JSON

{
  "status": "ok"
}
📡 API Documentation
1️⃣ POST /api/metrics
Stores a metric.

Request
Bash

curl -X POST http://localhost:8000/api/metrics \
-H "Content-Type: application/json" \
-d '{
  "timestamp": "2026-02-25T10:00:00Z",
  "value": 100,
  "type": "cpu"
}'
Success Response
JSON

{
  "message": "created"
}
Status Code: 201 Created

2️⃣ GET /api/metrics/summary
Returns aggregated metrics.

Request
Bash

curl "http://localhost:8000/api/metrics/summary?type=cpu&period=daily"
Response
JSON

{
  "type": "cpu",
  "period": "daily",
  "average": 100.0,
  "count": 1
}
3️⃣ GET /api/external
Calls external service protected by circuit breaker.

⚡ Caching Strategy
Read-through caching

Cache key format:

Code

summary:{type}:{period}
Implemented using Redis SETEX

Configurable TTL via environment variable

Example Redis key:

Code

summary:cpu:daily
🚦 Rate Limiting
Global IP-based rate limiting

Default: 5 requests per minute per IP

Implemented using Redis atomic INCR + EXPIRE

When limit exceeded:

Code

HTTP 429 Too Many Requests
Retry-After: <seconds>
🔁 Circuit Breaker Pattern
Three states implemented:

CLOSED
Normal operation

Failures monitored

OPEN
Triggered after failure threshold

Requests immediately return fallback

HALF-OPEN
After reset timeout

Allows one test request

Success → CLOSE

Failure → OPEN

Configuration via environment variables:

Code

CB_FAILURE_THRESHOLD
CB_RESET_TIMEOUT
EXTERNAL_SERVICE_FAILURE_RATE
🧪 Running Tests
If using pytest:

Bash

pytest
Tests cover:

Rate limiter logic

Circuit breaker transitions

API integration

Caching behavior

🔧 Environment Variables
Create .env file from .env.example.

Example:

Code

REDIS_HOST=redis
REDIS_PORT=6379

CACHE_TTL=300

RATE_LIMIT_THRESHOLD=5
RATE_LIMIT_WINDOW=60

CB_FAILURE_THRESHOLD=3
CB_RESET_TIMEOUT=30

EXTERNAL_SERVICE_FAILURE_RATE=0.1
🐳 Docker Compose Health Checks
Both services include health checks:

API health endpoint

Redis ping check

This ensures container readiness before interaction.

📂 Project Structure
Code

src/
  api/
  services/
  config/
  models/
tests/
docker-compose.yml
Dockerfile
.env.example
README.md
📈 Key Resilience Features
Feature	Implementation
Caching	Redis SETEX
Rate Limiting	Redis INCR + EXPIRE
Circuit Breaker	Stateful async-safe class
Fault Tolerance	Graceful fallback
Containerization	Docker + health checks

🎯 Design Trade-offs
In-memory metrics store for simplicity

TTL-based cache invalidation

Fixed window rate limiting (simple & efficient)

Single-instance circuit breaker (per app instance)

🏁 Conclusion
This project demonstrates how to build:

High-performance

Fault-tolerant

Production-ready

Containerized backend services

using modern backend engineering practices.