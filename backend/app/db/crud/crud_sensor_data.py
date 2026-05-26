from sqlalchemy.orm import Session
from app.db.models.sensor_data import SensorData


def insert_sensor_data(db: Session, data: dict):
    sensor_data = SensorData(**data)
    db.add(sensor_data)
    db.commit()
    db.refresh(sensor_data)
    return sensor_data


def get_latest_sensor_data(db: Session, sensor_id: int):
    return (
        db.query(SensorData)
        .filter(SensorData.sensor_id == sensor_id)
        .order_by(SensorData.timestamp.desc())
        .first()
    )

print("crud_sensor_data.py loaded")
print("Available:", dir())
