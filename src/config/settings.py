import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
    REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

    CACHE_TTL = int(os.getenv("CACHE_TTL", 300))

    RATE_LIMIT = int(os.getenv("RATE_LIMIT", 5))
    RATE_LIMIT_WINDOW = int(os.getenv("RATE_LIMIT_WINDOW", 60))

    CB_FAILURE_THRESHOLD = int(os.getenv("CB_FAILURE_THRESHOLD", 3))
    CB_RESET_TIMEOUT = int(os.getenv("CB_RESET_TIMEOUT", 10))

settings = Settings()