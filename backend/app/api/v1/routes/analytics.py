from fastapi import APIRouter
from app.services.similarity_service import machine_similarity
from app.services.rul_service import predict_rul

router = APIRouter()

@router.post("/similarity")
def similarity_api(payload: dict):
    return machine_similarity(
        payload["features"],
        payload["all_features"]
    )

@router.post("/rul")
def rul_api(payload: dict):
    return predict_rul(payload["sensor_values"])
