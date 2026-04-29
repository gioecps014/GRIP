"""
Risk scoring router
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Optional, List
import structlog
from uuid import UUID

from app.database import get_db
from app.schemas.risk_score_schema import (
    RiskScoreResponse,
    RiskScoreListResponse,
)
from app.services import auth_service, risk_service
from app.models.user import User

logger = structlog.get_logger()

router = APIRouter()


@router.get("/vendors", response_model=RiskScoreListResponse)
def list_vendor_risk_scores(
    skip: int = 0,
    limit: int = 100,
    risk_level: Optional[str] = None,
    reconciliation_id: Optional[UUID] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """List vendor risk scores"""
    scores = risk_service.get_vendor_risk_scores(
        db,
        org_id=current_user.organization_id,
        risk_level=risk_level,
        reconciliation_id=reconciliation_id,
        skip=skip,
        limit=limit
    )
    total = risk_service.count_vendor_risk_scores(
        db,
        org_id=current_user.organization_id,
        risk_level=risk_level,
        reconciliation_id=reconciliation_id
    )
    return {
        "items": scores,
        "total": total,
        "page": skip // limit + 1,
        "page_size": limit
    }


@router.get("/vendors/{vendor_gstin}", response_model=RiskScoreResponse)
def get_vendor_risk_score(
    vendor_gstin: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get risk score for a specific vendor"""
    score = risk_service.get_vendor_risk_score(db, vendor_gstin, current_user.organization_id)
    if not score:
        raise HTTPException(status_code=404, detail="Vendor risk score not found")
    return score


@router.get("/vendors/{vendor_gstin}/reconciliations/{recon_id}", response_model=RiskScoreResponse)
def get_vendor_risk_score_for_reconciliation(
    vendor_gstin: str,
    recon_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get vendor risk score for a specific reconciliation"""
    score = risk_service.get_vendor_risk_score_for_reconciliation(
        db, vendor_gstin, recon_id, current_user.organization_id
    )
    if not score:
        raise HTTPException(status_code=404, detail="Vendor risk score not found")
    return score


@router.get("/transactions", response_model=RiskScoreListResponse)
def list_transaction_risk_scores(
    skip: int = 0,
    limit: int = 100,
    risk_level: Optional[str] = None,
    reconciliation_id: Optional[UUID] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """List transaction risk scores"""
    scores = risk_service.get_transaction_risk_scores(
        db,
        org_id=current_user.organization_id,
        risk_level=risk_level,
        reconciliation_id=reconciliation_id,
        skip=skip,
        limit=limit
    )
    total = risk_service.count_transaction_risk_scores(
        db,
        org_id=current_user.organization_id,
        risk_level=risk_level,
        reconciliation_id=reconciliation_id
    )
    return {
        "items": scores,
        "total": total,
        "page": skip // limit + 1,
        "page_size": limit
    }


@router.post("/calculate/{recon_id}")
def calculate_risk_scores(
    recon_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Trigger risk score calculation for a reconciliation"""
    recon = risk_service.get_reconciliation(db, recon_id)
    if not recon:
        raise HTTPException(status_code=404, detail="Reconciliation not found")
    auth_service.check_organization_access(current_user, recon.created_by, db)
    
    result = risk_service.calculate_all_risk_scores(db, recon_id)
    logger.info(
        "Risk scores calculated",
        recon_id=recon_id,
        vendor_scores=result["vendor_scores"],
        transaction_scores=result["transaction_scores"]
    )
    return result


@router.get("/alerts", response_model=List[dict])
def get_risk_alerts(
    min_risk_score: int = 70,
    limit: int = 50,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get high-risk alerts"""
    alerts = risk_service.get_risk_alerts(
        db,
        org_id=current_user.organization_id,
        min_risk_score=min_risk_score,
        limit=limit
    )
    return alerts
