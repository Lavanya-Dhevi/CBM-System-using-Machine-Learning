from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.deps import get_db
from app.db.crud.crud_sensor import create_sensor, get_sensors_by_machine

router = APIRouter()

@router.post("/")
def add_sensor(sensor: dict, db: Session = Depends(get_db)):
    return create_sensor(db, sensor)

@router.get("/machine/{machine_id}")
def get_sensors(machine_id: int, db: Session = Depends(get_db)):
    return get_sensors_by_machine(db, machine_id)
