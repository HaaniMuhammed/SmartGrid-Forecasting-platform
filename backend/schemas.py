from pydantic import BaseModel
from datetime import datetime
class SensorDataCreate(BaseModel):
    voltage: float
    current: float
    power: float

class SensorDataResponse(BaseModel):
    id: int
    voltage: float
    current: float
    power: float
    timestamp: datetime

    class Config:
        orm_mode = True
