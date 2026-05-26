from sqlalchemy.orm import Session
from app.db.models.machine import Machine

def create_machine(db: Session, machine_data: dict):
    machine = Machine(**machine_data)
    db.add(machine)
    db.commit()
    db.refresh(machine)
    return machine

def get_machine_by_code(db: Session, machine_code: str):
    return db.query(Machine).filter(
        Machine.machine_code == machine_code
    ).first()

def get_all_machines(db: Session):
    return db.query(Machine).all()
