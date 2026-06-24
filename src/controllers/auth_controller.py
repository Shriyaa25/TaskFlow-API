from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from src.schemas import schemas
from src.database import get_db
from src.services.services import AuthService
from src.api.deps import get_current_user
from src.models.models import User

router = APIRouter(prefix="/api", tags=["auth", "users"])

@router.post("/auth/register", response_model=schemas.UserResponse, status_code=status.HTTP_201_CREATED)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    auth_service = AuthService(db)
    return auth_service.register_user(user)

@router.post("/auth/login", response_model=schemas.Token)
def login(user: schemas.UserCreate, db: Session = Depends(get_db)):
    auth_service = AuthService(db)
    return auth_service.authenticate_user(user)

@router.get("/users/me", response_model=schemas.UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user
