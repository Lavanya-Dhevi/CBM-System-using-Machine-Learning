from app.db.base import Base
from app.db.session import engine

# IMPORTANT: import models so SQLAlchemy knows them
from app.db.models.machine import Machine
from app.db.models.sensor import Sensor
from app.db.models.sensor_data import SensorData

def init_db():
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("Tables created successfully.")

if __name__ == "__main__":
    init_db()
