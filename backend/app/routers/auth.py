"""
Authentication router
"""

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
import structlog

from app.database import get_db
from app.schemas.user_schema import Token, UserCreate, UserLogin, UserResponse
from app.services import auth_service
from app.models.user import User

logger = structlog.get_logger()

router = APIRouter()


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(user: UserCreate, db: Session = Depends(get_db)):
    """Register a new user"""
    db_user = auth_service.get_user_by_email(db, user.email)
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    db_user = auth_service.create_user(db, user)
    logger.info("User registered", email=user.email, user_id=str(db_user.id))
    return db_user


@router.post("/login", response_model=Token)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    """Login with email and password"""
    user = auth_service.authenticate_user(db, form_data.username, form_data.password)
    if not user:
        logger.warning("Login failed", email=form_data.username)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = auth_service.create_access_token(data={"user_id": str(user.id), "email": user.email, "role": user.role})
    refresh_token = auth_service.create_refresh_token(data={"user_id": str(user.id)})
    logger.info("User logged in", email=user.email, user_id=str(user.id))
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
        "expires_in": 3600,
    }


@router.post("/refresh", response_model=Token)
def refresh_token(current_user: User = Depends(auth_service.get_current_user)):
    """Refresh access token"""
    access_token = auth_service.create_access_token(data={"user_id": str(current_user.id), "email": current_user.email, "role": current_user.role})
    return {
        "access_token": access_token,
        "refresh_token": current_user.refresh_token,
        "token_type": "bearer",
        "expires_in": 3600,
    }


@router.get("/me", response_model=UserResponse)
def read_users_me(current_user: User = Depends(auth_service.get_current_user)):
    """Get current user profile"""
    return current_user
