from pydantic import BaseModel

class SensorCreate(BaseModel):
    sensor_type: str
    unit: str
    machine_id: int
