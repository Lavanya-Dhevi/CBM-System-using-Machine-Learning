from fastapi import APIRouter

print(">>> health endpoint loaded")

router = APIRouter()

@router.get("/health", tags=["Health"])
def health():
    return {"status": "CBM Backend OK"}
