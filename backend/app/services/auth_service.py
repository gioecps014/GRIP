"""
Authentication and authorization service
"""

from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from sqlalchemy.orm import Session
import structlog

from app.database import get_db
from app.models.user import User
from app.schemas.user_schema import UserCreate, TokenData
from app.config import settings

logger = structlog.get_logger()

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt


def create_refresh_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt


def authenticate_user(db: Session, email: str, password: str) -> Optional[User]:
    user = get_user_by_email(db, email)
    if not user:
        return None
    if not verify_password(password, user.password_hash):
        return None
    return user


def get_user_by_email(db: Session, email: str) -> Optional[User]:
    return db.query(User).filter(User.email == email).first()


def get_user(db: Session, user_id: str) -> Optional[User]:
    return db.query(User).filter(User.id == user_id).first()


def create_user(db: Session, user: UserCreate, org_id: Optional[str] = None) -> User:
    hashed_password = get_password_hash(user.password)
    db_user = User(
        email=user.email,
        password_hash=hashed_password,
        full_name=user.full_name,
        role=user.role if hasattr(user, 'role') else "BUSINESS_USER",
        organization_id=org_id or user.organization_id
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    logger.info("User created", email=user.email, user_id=str(db_user.id))
    return db_user


def get_current_user(db: Session = Depends(get_db), token_data: TokenData = Depends(...)) -> User:
    user = get_user(db, token_data.user_id)
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    if not user.is_active:
        raise HTTPException(status_code=401, detail="User inactive")
    return user


def check_role(user: User, allowed_roles: list) -> bool:
    if user.role not in allowed_roles:
        raise HTTPException(
            status_code=403,
            detail=f"Insufficient permissions. Required roles: {allowed_roles}"
        )
    return True


def check_organization_access(current_user: User, target_user_id: str, db: Session) -> bool:
    target_user = get_user(db, target_user_id)
    if not target_user:
        raise HTTPException(status_code=404, detail="Target user not found")
    if current_user.organization_id != target_user.organization_id:
        if current_user.role not in ["SUPER_ADMIN", "GOVT_OFFICIAL"]:
            raise HTTPException(
                status_code=403,
                detail="Access denied: different organization"
            )
    return True
