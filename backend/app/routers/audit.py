"""
Audit trail router
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Optional
import structlog
from uuid import UUID

from app.database import get_db
from app.schemas.audit_schema import (
    AuditEventResponse,
    AuditEventListResponse,
)
from app.services import auth_service, audit_service
from app.models.user import User

logger = structlog.get_logger()

router = APIRouter()


@router.get("/", response_model=AuditEventListResponse)
def list_audit_events(
    skip: int = 0,
    limit: int = 100,
    user_id: Optional[UUID] = None,
    action_type: Optional[str] = None,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """List audit events (admin only)"""
    auth_service.check_role(current_user, ["SUPER_ADMIN", "CA_ADMIN", "GOVT_OFFICIAL"])
    
    events = audit_service.get_audit_events(
        db,
        org_id=current_user.organization_id,
        user_id=user_id,
        action_type=action_type,
        start_date=start_date,
        end_date=end_date,
        skip=skip,
        limit=limit
    )
    total = audit_service.count_audit_events(
        db,
        org_id=current_user.organization_id,
        user_id=user_id,
        action_type=action_type,
        start_date=start_date,
        end_date=end_date
    )
    return {
        "items": events,
        "total": total,
        "page": skip // limit + 1,
        "page_size": limit
    }


@router.get("/{event_id}", response_model=AuditEventResponse)
def get_audit_event(
    event_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get audit event by ID"""
    event = audit_service.get_audit_event(db, event_id)
    if not event:
        raise HTTPException(status_code=404, detail="Audit event not found")
    auth_service.check_organization_access(current_user, event.user_id, db)
    return event


@router.get("/record/{record_id}", response_model=AuditEventListResponse)
def get_audit_events_for_record(
    record_id: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get audit events for a specific record"""
    events = audit_service.get_audit_events_for_record(
        db,
        record_id=record_id,
        org_id=current_user.organization_id,
        skip=skip,
        limit=limit
    )
    total = audit_service.count_audit_events_for_record(
        db,
        record_id=record_id,
        org_id=current_user.organization_id
    )
    return {
        "items": events,
        "total": total,
        "page": skip // limit + 1,
        "page_size": limit
    }


@router.get("/user/{user_id}", response_model=AuditEventListResponse)
def get_audit_events_for_user(
    user_id: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get audit events for a specific user"""
    auth_service.check_organization_access(current_user, user_id, db)
    
    events = audit_service.get_audit_events(
        db,
        org_id=current_user.organization_id,
        user_id=user_id,
        skip=skip,
        limit=limit
    )
    total = audit_service.count_audit_events(
        db,
        org_id=current_user.organization_id,
        user_id=user_id
    )
    return {
        "items": events,
        "total": total,
        "page": skip // limit + 1,
        "page_size": limit
    }


@router.get("/verify/{event_id}")
def verify_audit_event(
    event_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Verify integrity of an audit event"""
    event = audit_service.get_audit_event(db, event_id)
    if not event:
        raise HTTPException(status_code=404, detail="Audit event not found")
    auth_service.check_organization_access(current_user, event.user_id, db)
    
    is_valid = audit_service.verify_event_integrity(db, event_id)
    
    logger.info(
        "Audit event verified",
        event_id=event_id,
        is_valid=is_valid,
        verified_by=current_user.id
    )
    
    return {
        "event_id": event_id,
        "is_valid": is_valid,
        "hash_chain_intact": event.current_hash == event.digital_signature if event.digital_signature else False,
        "tamper_detected": event.is_tampered
    }


@router.get("/export", response_model=AuditEventListResponse)
def export_audit_events(
    start_date: str,
    end_date: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Export audit events for a date range"""
    auth_service.check_role(current_user, ["SUPER_ADMIN", "CA_ADMIN", "GOVT_OFFICIAL"])
    
    events = audit_service.get_audit_events(
        db,
        org_id=current_user.organization_id,
        start_date=start_date,
        end_date=end_date,
        skip=0,
        limit=10000
    )
    
    logger.info(
        "Audit events exported",
        org_id=str(current_user.organization_id),
        event_count=len(events),
        exported_by=current_user.id
    )
    
    return {
        "items": events,
        "total": len(events),
        "page": 1,
        "page_size": 10000
    }
