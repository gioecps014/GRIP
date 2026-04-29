"""
Users router
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import structlog

from app.database import get_db
from app.schemas.user_schema import UserResponse, UserUpdate
from app.services import auth_service, user_service
from app.models.user import User

logger = structlog.get_logger()

router = APIRouter()


@router.get("/", response_model=List[UserResponse])
def list_users(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """List all users (admin only)"""
    auth_service.check_role(current_user, ["SUPER_ADMIN", "CA_ADMIN"])
    users = user_service.get_users(db, skip=skip, limit=limit)
    return users


@router.get("/{user_id}", response_model=UserResponse)
def get_user(
    user_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get user by ID"""
    auth_service.check_organization_access(current_user, user_id, db)
    user = user_service.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.put("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: str,
    user_update: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Update user"""
    auth_service.check_organization_access(current_user, user_id, db)
    updated_user = user_service.update_user(db, user_id, user_update)
    if not updated_user:
        raise HTTPException(status_code=404, detail="User not found")
    logger.info("User updated", user_id=user_id, updated_by=current_user.id)
    return updated_user


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(
    user_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Delete user (soft delete)"""
    auth_service.check_role(current_user, ["SUPER_ADMIN", "CA_ADMIN"])
    success = user_service.delete_user(db, user_id)
    if not success:
        raise HTTPException(status_code=404, detail="User not found")
    logger.info("User deleted", user_id=user_id, deleted_by=current_user.id)
    return None
