from app.db.session import SessionLocal
from app.db.crud.crud_sensor_data import insert_sensor_data, get_latest_sensor_data
from app.db.crud.crud_sensor import get_sensors_by_machine
from app.db.crud.crud_machine import get_machine_by_code

db = SessionLocal()

machine = get_machine_by_code(db, "M-1001")
sensor = get_sensors_by_machine(db, machine.id)[0]

data = {
    "sensor_id": sensor.id,
    "value": 12.5
}

insert_sensor_data(db, data)

latest = get_latest_sensor_data(db, sensor.id)
if latest:
    print("Latest sensor value:", latest.value)
    print("Timestamp:", latest.timestamp)
else:
    print("No sensor data found")

db.close()
