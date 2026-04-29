"""
Dashboard router
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
import structlog
from uuid import UUID

from app.database import get_db
from app.schemas.dashboard_schema import DashboardSummary
from app.services import auth_service, dashboard_service
from app.models.user import User

logger = structlog.get_logger()

router = APIRouter()


@router.get("/summary", response_model=DashboardSummary)
def get_dashboard_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get dashboard summary for organization"""
    summary = dashboard_service.get_dashboard_summary(
        db, current_user.organization_id
    )
    return summary


@router.get("/reconciliation-health")
def get_reconciliation_health(
    period: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get reconciliation health metrics"""
    health = dashboard_service.get_reconciliation_health(
        db, current_user.organization_id, period
    )
    return health


@router.get("/risk-distribution")
def get_risk_distribution(
    reconciliation_id: UUID = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get risk distribution across vendors"""
    distribution = dashboard_service.get_risk_distribution(
        db, current_user.organization_id, reconciliation_id
    )
    return distribution


@router.get("/compliance-status")
def get_compliance_status(
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get compliance status and alerts"""
    status = dashboard_service.get_compliance_status(
        db, current_user.organization_id
    )
    return status


@router.get("/high-risk-items")
def get_high_risk_items(
    limit: int = 50,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get high-risk items requiring attention"""
    items = dashboard_service.get_high_risk_items(
        db, current_user.organization_id, limit
    )
    return {"items": items, "count": len(items)}


@router.get("/trends")
def get_reconciliation_trends(
    months: int = 6,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get reconciliation trends over time"""
    trends = dashboard_service.get_reconciliation_trends(
        db, current_user.organization_id, months
    )
    return trends


@router.get("/vendor-risk-summary")
def get_vendor_risk_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get vendor risk summary"""
    summary = dashboard_service.get_vendor_risk_summary(
        db, current_user.organization_id
    )
    return summary


@router.get("/itc-reconciliation")
def get_itc_reconciliation_status(
    period: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get ITC reconciliation status"""
    status = dashboard_service.get_itc_reconciliation_status(
        db, current_user.organization_id, period
    )
    return status


@router.get("/sales-reconciliation")
def get_sales_reconciliation_status(
    period: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get sales reconciliation status"""
    status = dashboard_service.get_sales_reconciliation_status(
        db, current_user.organization_id, period
    )
    return status


@router.get("/alerts")
def get_dashboard_alerts(
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get active dashboard alerts"""
    alerts = dashboard_service.get_dashboard_alerts(
        db, current_user.organization_id
    )
    return {"alerts": alerts, "count": len(alerts)}
