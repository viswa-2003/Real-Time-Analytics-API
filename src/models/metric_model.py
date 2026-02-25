from pydantic import BaseModel
from datetime import datetime

class Metric(BaseModel):
    timestamp: datetime
    value: float
    type: str