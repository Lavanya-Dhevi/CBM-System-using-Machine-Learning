from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.deps import get_db
from app.schemas.sensor_data import SensorDataCreate
from app.db.crud.crud_sensor_data import insert_sensor_data, get_latest_sensor_data

router = APIRouter()

@router.post("/")
def add_sensor_data(data: SensorDataCreate, db: Session = Depends(get_db)):
    return insert_sensor_data(db, data)

@router.get("/{sensor_id}")
def get_latest_data(sensor_id: int, db: Session = Depends(get_db)):
    return get_latest_sensor_data(db, sensor_id)
