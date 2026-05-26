from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.db.session import engine
from app.db.base import Base
from app.api.v1.router import api_router

print(">>> main.py loaded")

# -----------------------------
# Create FastAPI app (ONCE)
# -----------------------------
app = FastAPI(
    title="CBM Backend System",
    version="1.0.0"
)

# -----------------------------
# CORS (Vite Frontend)
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"  # Vite dev server
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# Create DB tables
# -----------------------------
Base.metadata.create_all(bind=engine)

# -----------------------------
# API Router
# -----------------------------
app.include_router(api_router, prefix="/api/v1")

# -----------------------------
# Root Endpoint
# -----------------------------
@app.get("/")
def root():
    return {"message": "CBM Backend running"}

@app.get("/api/health")
def health():
    return {"status": "Proxy working"}

