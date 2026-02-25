from fastapi import FastAPI
from src.api.metrics import router as metrics_router
from src.api.health import router as health_router

app = FastAPI()

app.include_router(metrics_router, prefix="/api")
app.include_router(health_router)