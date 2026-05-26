from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from app.db.models import User
from app.core.security import verify_password, create_access_token, get_user
from sqlalchemy.orm import Session
from app.db.session import get_db

router = APIRouter(tags=["Authentication"])

# --- LOGIN ENDPOINT ---
@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # Fetch user from DB
    user = db.query(User).filter(User.username == form_data.username).first()
    
    if not user:
        raise HTTPException(status_code=400, detail="Invalid credentials")
    
    if not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Invalid credentials")
    
    # Create JWT token with role
    access_token = create_access_token(
        data={
            "sub": user.username,
            "role": user.role  # <--- Include role here
        }
    )
    
    return {"access_token": access_token, "token_type": "bearer"}
