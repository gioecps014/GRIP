"""
Reports router
"""

from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy.orm import Session
import structlog
from typing import Optional
from uuid import UUID

from app.database import get_db
from app.schemas.report_schema import (
    ReportCreate,
    ReportResponse,
    ReportListResponse,
)
from app.services import auth_service, report_service
from app.models.user import User
from app.workers.tasks import generate_report_task

logger = structlog.get_logger()

router = APIRouter()


@router.post("/", response_model=ReportResponse, status_code=status.HTTP_202_ACCEPTED)
def generate_report(
    report: ReportCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Generate a report (async)"""
    recon = report_service.get_reconciliation(db, report.reconciliation_id)
    if not recon:
        raise HTTPException(status_code=404, detail="Reconciliation not found")
    auth_service.check_organization_access(current_user, recon.created_by, db)
    
    # Create report record
    db_report = report_service.create_report(
        db=db,
        report=report,
        organization_id=current_user.organization_id,
        generated_by=current_user.id
    )
    
    # Queue async generation
    task = generate_report_task.delay(str(db_report.id))
    
    logger.info(
        "Report generation queued",
        report_id=str(db_report.id),
        report_type=report.report_type,
        task_id=task.id
    )
    
    return db_report


@router.get("/{report_id}", response_model=ReportResponse)
def get_report(
    report_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get report by ID"""
    report = report_service.get_report(db, report_id)
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    auth_service.check_organization_access(current_user, report.generated_by, db)
    return report


@router.get("/", response_model=ReportListResponse)
def list_reports(
    skip: int = 0,
    limit: int = 100,
    reconciliation_id: Optional[UUID] = None,
    report_type: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """List reports"""
    reports = report_service.get_reports(
        db,
        org_id=current_user.organization_id,
        reconciliation_id=reconciliation_id,
        report_type=report_type,
        skip=skip,
        limit=limit
    )
    total = report_service.count_reports(
        db,
        org_id=current_user.organization_id,
        reconciliation_id=reconciliation_id,
        report_type=report_type
    )
    return {
        "items": reports,
        "total": total,
        "page": skip // limit + 1,
        "page_size": limit
    }


@router.post("/{report_id}/download")
def download_report(
    report_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get download link for report"""
    report = report_service.get_report(db, report_id)
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    auth_service.check_organization_access(current_user, report.generated_by, db)
    
    if not report.file_path:
        raise HTTPException(
            status_code=404,
            detail="Report file not yet generated"
        )
    
    # Increment download count
    report_service.increment_download_count(db, report_id)
    
    logger.info(
        "Report downloaded",
        report_id=report_id,
        downloaded_by=current_user.id
    )
    
    return {
        "download_url": f"/api/v1/reports/{report_id}/file",
        "file_path": report.file_path,
        "file_format": report.file_format,
        "file_size_bytes": report.file_size_bytes
    }


@router.get("/reconciliation/{recon_id}", response_model=ReportListResponse)
def get_reports_for_reconciliation(
    recon_id: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get all reports for a reconciliation"""
    recon = report_service.get_reconciliation(db, recon_id)
    if not recon:
        raise HTTPException(status_code=404, detail="Reconciliation not found")
    auth_service.check_organization_access(current_user, recon.created_by, db)
    
    reports = report_service.get_reports(
        db,
        reconciliation_id=recon_id,
        skip=skip,
        limit=limit
    )
    total = report_service.count_reports(db, reconciliation_id=recon_id)
    return {
        "items": reports,
        "total": total,
        "page": skip // limit + 1,
        "page_size": limit
    }


@router.post("/bulk-generate")
def bulk_generate_reports(
    reconciliation_id: str,
    report_types: list[str],
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Generate multiple reports for a reconciliation"""
    recon = report_service.get_reconciliation(db, reconciliation_id)
    if not recon:
        raise HTTPException(status_code=404, detail="Reconciliation not found")
    auth_service.check_organization_access(current_user, recon.created_by, db)
    
    report_ids = []
    for report_type in report_types:
        report_create = ReportCreate(
            reconciliation_id=UUID(reconciliation_id),
            report_type=report_type,
            file_format="PDF"
        )
        db_report = report_service.create_report(
            db=db,
            report=report_create,
            organization_id=current_user.organization_id,
            generated_by=current_user.id
        )
        task = generate_report_task.delay(str(db_report.id))
        report_ids.append(str(db_report.id))
    
    logger.info(
        "Bulk report generation queued",
        reconciliation_id=reconciliation_id,
        report_count=len(report_ids),
        types=report_types
    )
    
    return {
        "message": f"Queued {len(report_ids)} reports for generation",
        "report_ids": report_ids
    }
