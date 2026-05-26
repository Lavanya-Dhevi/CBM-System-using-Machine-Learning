from sqlalchemy.orm import Session
from app.db.models.alert import Alert

def create_alert(db: Session, alert_data: dict):
    alert = Alert(**alert_data)
    db.add(alert)
    db.commit()
    db.refresh(alert)
    return alert

def get_high_severity_alerts(db: Session):
    return db.query(Alert).filter(
        Alert.severity == "HIGH"
    ).all()

print("crud_alert.py loaded")
print("Available:", dir())
