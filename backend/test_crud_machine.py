from app.db.session import SessionLocal
from app.db.crud.crud_machine import create_machine, get_all_machines

db = SessionLocal()

machine_data = {
    "machine_code": "M-1001",
    "machine_type": "CNC_MILL",
    "location": "Plant-1"
}

machine = create_machine(db, machine_data)
print("Inserted Machine:", machine.machine_code)

machines = get_all_machines(db)
print("Total Machines:", len(machines))

db.close()
