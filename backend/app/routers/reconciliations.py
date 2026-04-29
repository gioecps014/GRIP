"""
Reconciliation router
"""

from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy.orm import Session
import structlog
from typing import Optional
from uuid import UUID

from app.database import get_db
from app.schemas.reconciliation_schema import (
    ReconciliationCreate,
    ReconciliationResponse,
    ReconciliationSummary,
    ReconciliationStatusUpdate,
)
from app.services import reconciliation_service, auth_service
from app.models.user import User
from app.workers.tasks import run_reconciliation_task

logger = structlog.get_logger()

router = APIRouter()


@router.post("/", response_model=ReconciliationResponse, status_code=status.HTTP_202_ACCEPTED)
def start_reconciliation(
    reconciliation: ReconciliationCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Start a reconciliation (async)"""
    # Create reconciliation record
    db_recon = reconciliation_service.create_reconciliation(
        db=db,
        org_id=current_user.organization_id,
        gstin=reconciliation.gstin,
        tax_period=reconciliation.tax_period,
        created_by=current_user.id
    )
    
    # Queue async task
    task = run_reconciliation_task.delay(str(db_recon.id))
    
    # Update with Celery task ID
    reconciliation_service.update_reconciliation_task_id(
        db, db_recon.id, task.id
    )
    
    logger.info(
        "Reconciliation started",
        recon_id=str(db_recon.id),
        org_id=str(current_user.organization_id),
        task_id=task.id
    )
    
    return db_recon


@router.get("/{recon_id}", response_model=ReconciliationResponse)
def get_reconciliation(
    recon_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get reconciliation by ID"""
    recon = reconciliation_service.get_reconciliation(db, recon_id)
    if not recon:
        raise HTTPException(status_code=404, detail="Reconciliation not found")
    auth_service.check_organization_access(current_user, recon.created_by, db)
    return recon


@router.get("/{recon_id}/summary", response_model=ReconciliationSummary)
def get_reconciliation_summary(
    recon_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get reconciliation summary with bucket counts"""
    recon = reconciliation_service.get_reconciliation(db, recon_id)
    if not recon:
        raise HTTPException(status_code=404, detail="Reconciliation not found")
    auth_service.check_organization_access(current_user, recon.created_by, db)
    
    summary = reconciliation_service.get_reconciliation_summary(db, recon_id)
    return summary


@router.get("/", response_model=list[ReconciliationResponse])
def list_reconciliations(
    skip: int = 0,
    limit: int = 100,
    gstin: Optional[str] = None,
    period: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """List reconciliations for organization"""
    reconciliations = reconciliation_service.get_organization_reconciliations(
        db, current_user.organization_id, skip, limit, gstin, period
    )
    return reconciliations


@router.put("/{recon_id}/status", response_model=ReconciliationResponse)
def update_reconciliation_status(
    recon_id: str,
    status_update: ReconciliationStatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Update reconciliation status"""
    recon = reconciliation_service.get_reconciliation(db, recon_id)
    if not recon:
        raise HTTPException(status_code=404, detail="Reconciliation not found")
    auth_service.check_organization_access(current_user, recon.created_by, db)
    
    updated = reconciliation_service.update_reconciliation_status(
        db, recon_id, status_update.status
    )
    logger.info(
        "Reconciliation status updated",
        recon_id=recon_id,
        status=status_update.status,
        updated_by=current_user.id
    )
    return updated


@router.post("/{recon_id}/run-now")
def run_reconciliation_now(
    recon_id: str,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Trigger reconciliation to run immediately"""
    recon = reconciliation_service.get_reconciliation(db, recon_id)
    if not recon:
        raise HTTPException(status_code=404, detail="Reconciliation not found")
    auth_service.check_organization_access(current_user, recon.created_by, db)
    
    task = run_reconciliation_task.delay(recon_id)
    reconciliation_service.update_reconciliation_task_id(db, recon_id, task.id)
    
    logger.info(
        "Reconciliation triggered",
        recon_id=recon_id,
        task_id=task.id
    )
    return {"message": "Reconciliation queued", "task_id": task.id}
