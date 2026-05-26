from fastapi import APIRouter
from app.api.v1.routes import machines, sensors, sensor_data, alerts
from app.api.v1.routes import analytics
from app.api.v1.endpoints import health, auth

print(">>> api/v1/router.py loaded")

api_router = APIRouter()

api_router.include_router(machines.router, prefix="/machines", tags=["Machines"])
api_router.include_router(sensors.router, prefix="/sensors", tags=["Sensors"])
api_router.include_router(sensor_data.router, prefix="/sensor-data", tags=["Sensor Data"])
api_router.include_router(alerts.router, prefix="/alerts", tags=["Alerts"])
api_router.include_router(analytics.router, prefix="/analytics", tags=["Analytics"])
api_router.include_router(health.router, tags=["Health"])
api_router.include_router(auth.router)

print("API router loaded")
