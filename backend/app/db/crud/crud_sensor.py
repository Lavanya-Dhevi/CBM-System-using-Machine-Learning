from sqlalchemy.orm import Session
from app.db.models.sensor import Sensor


def create_sensor(db: Session, sensor_data: dict):
    sensor = Sensor(**sensor_data)
    db.add(sensor)
    db.commit()
    db.refresh(sensor)
    return sensor


def get_sensors_by_machine(db: Session, machine_id: int):
    return db.query(Sensor).filter(Sensor.machine_id == machine_id).all()

print("crud_sensor.py loaded successfully")
print("Functions available:", dir())
