from pydantic import BaseModel

class SensorDataCreate(BaseModel):
    sensor_id: int
    value: float
