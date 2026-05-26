from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.deps import get_db
from app.schemas.machine import MachineCreate
from app.db.crud.crud_machine import create_machine, get_all_machines

router = APIRouter()

@router.post("/")
def add_machine(machine: MachineCreate, db: Session = Depends(get_db)):
    return create_machine(db, machine)


@router.get("/")
def list_machines(db: Session = Depends(get_db)):
    return get_all_machines(db)
