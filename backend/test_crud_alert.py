from app.db.session import SessionLocal
from app.db.crud.crud_alert import create_alert, get_high_severity_alerts
from app.db.crud.crud_machine import get_machine_by_code

db = SessionLocal()

machine = get_machine_by_code(db, "M-1001")

alert_data = {
    "machine_id": machine.id,
    "alert_type": "Bearing Failure Risk",
    "severity": "HIGH",
    "confidence": 0.82
}

alert = create_alert(db, alert_data)
print("Alert created with ID:", alert.id)

alerts = get_high_severity_alerts(db)
print("High severity alerts:", len(alerts))

db.close()
