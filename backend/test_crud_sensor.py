from app.db.session import SessionLocal
from app.db.crud.crud_sensor import create_sensor, get_sensors_by_machine
from app.db.crud.crud_machine import get_machine_by_code

db = SessionLocal()

machine = get_machine_by_code(db, "M-1001")

sensor_data = {
    "name": "Vibration",
    "unit": "mm/s",
    "machine_id": machine.id
}

sensor = create_sensor(db, sensor_data)
print("Inserted Sensor:", sensor.name,sensor.unit)

sensors = get_sensors_by_machine(db, machine.id)
print("Sensors attached:", len(sensors))

db.close()
