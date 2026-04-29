"""
Mismatches router
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Optional
import structlog
from uuid import UUID

from app.database import get_db
from app.schemas.mismatch_schema import (
    MismatchResponse,
    MismatchUpdate,
    MismatchListResponse,
)
from app.services import auth_service, mismatch_service
from app.models.user import User

logger = structlog.get_logger()

router = APIRouter()


@router.get("/", response_model=MismatchListResponse)
def list_mismatches(
    skip: int = 0,
    limit: int = 100,
    reconciliation_id: Optional[UUID] = None,
    severity: Optional[str] = None,
    mismatch_type: Optional[str] = None,
    resolved: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """List mismatches with filters"""
    mismatches = mismatch_service.get_mismatches(
        db,
        org_id=current_user.organization_id,
        reconciliation_id=reconciliation_id,
        severity=severity,
        mismatch_type=mismatch_type,
        resolved=resolved,
        skip=skip,
        limit=limit
    )
    total = mismatch_service.count_mismatches(
        db,
        org_id=current_user.organization_id,
        reconciliation_id=reconciliation_id,
        severity=severity,
        mismatch_type=mismatch_type,
        resolved=resolved
    )
    return {
        "items": mismatches,
        "total": total,
        "page": skip // limit + 1,
        "page_size": limit
    }


@router.get("/{mismatch_id}", response_model=MismatchResponse)
def get_mismatch(
    mismatch_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get mismatch by ID"""
    mismatch = mismatch_service.get_mismatch(db, mismatch_id)
    if not mismatch:
        raise HTTPException(status_code=404, detail="Mismatch not found")
    # Check org access via reconciliation
    auth_service.check_organization_access(current_user, mismatch.reconciliation.created_by, db)
    return mismatch


@router.put("/{mismatch_id}", response_model=MismatchResponse)
def update_mismatch(
    mismatch_id: str,
    mismatch_update: MismatchUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Update mismatch (e.g., mark as resolved)"""
    mismatch = mismatch_service.get_mismatch(db, mismatch_id)
    if not mismatch:
        raise HTTPException(status_code=404, detail="Mismatch not found")
    auth_service.check_organization_access(current_user, mismatch.reconciliation.created_by, db)
    
    updated = mismatch_service.update_mismatch(
        db,
        mismatch_id,
        mismatch_update,
        resolved_by=current_user.id
    )
    logger.info(
        "Mismatch updated",
        mismatch_id=mismatch_id,
        resolved=mismatch_update.resolved,
        updated_by=current_user.id
    )
    return updated


@router.get("/reconciliation/{recon_id}", response_model=MismatchListResponse)
def get_mismatches_by_reconciliation(
    recon_id: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get all mismatches for a reconciliation"""
    recon = mismatch_service.get_reconciliation(db, recon_id)
    if not recon:
        raise HTTPException(status_code=404, detail="Reconciliation not found")
    auth_service.check_organization_access(current_user, recon.created_by, db)
    
    mismatches = mismatch_service.get_mismatches(
        db,
        reconciliation_id=recon_id,
        skip=skip,
        limit=limit
    )
    total = mismatch_service.count_mismatches(db, reconciliation_id=recon_id)
    return {
        "items": mismatches,
        "total": total,
        "page": skip // limit + 1,
        "page_size": limit
    }


@router.get("/high-risk", response_model=MismatchListResponse)
def get_high_risk_mismatches(
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get high and critical risk mismatches"""
    mismatches = mismatch_service.get_mismatches(
        db,
        org_id=current_user.organization_id,
        severity="HIGH",
        skip=skip,
        limit=limit
    )
    total = mismatch_service.count_mismatches(
        db,
        org_id=current_user.organization_id,
        severity="HIGH"
    )
    return {
        "items": mismatches,
        "total": total,
        "page": skip // limit + 1,
        "page_size": limit
    }
