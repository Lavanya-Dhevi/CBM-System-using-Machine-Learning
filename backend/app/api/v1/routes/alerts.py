from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.deps import get_db
from app.db.crud.crud_alert import create_alert, get_high_severity_alerts

router = APIRouter()

@router.post("/")
def create_alert_api(alert: dict, db: Session = Depends(get_db)):
    return create_alert(db, alert)

@router.get("/high")
def get_high_alerts(db: Session = Depends(get_db)):
    return get_high_severity_alerts(db)
