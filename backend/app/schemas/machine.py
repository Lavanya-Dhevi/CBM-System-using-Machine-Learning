from pydantic import BaseModel
from typing import Optional

class MachineCreate(BaseModel):
    machine_code: str
    machine_type: str
    location: Optional[str] = None
