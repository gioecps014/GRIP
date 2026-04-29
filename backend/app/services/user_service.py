"""
User management service
"""

from sqlalchemy.orm import Session
from typing import Optional
import structlog

from app.models.user import User
from app.schemas.user_schema import UserUpdate

logger = structlog.get_logger()


def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(User).offset(skip).limit(limit).all()


def get_user(db: Session, user_id: str) -> Optional[User]:
    return db.query(User).filter(User.id == user_id).first()


def update_user(db: Session, user_id: str, user_update: UserUpdate) -> Optional[User]:
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        return None
    update_data = user_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_user, key, value)
    db.commit()
    db.refresh(db_user)
    logger.info("User updated", user_id=user_id)
    return db_user


def delete_user(db: Session, user_id: str) -> bool:
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        return False
    # Soft delete: set is_active=False
    db_user.is_active = False
    db.commit()
    logger.info("User soft-deleted", user_id=user_id)
    return True
