from pydantic import BaseModel

class AlertCreate(BaseModel):
    machine_id: int
    alert_type: str
    severity: str
    confidence: float
