"""
Dashboard Pydantic schemas
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from uuid import UUID
from datetime import datetime
from decimal import Decimal


class RiskDistribution(BaseModel):
    low: int = 0
    medium: int = 0
    high: int = 0
    critical: int = 0


class ComplianceStatus(BaseModel):
    reconciliations_complete: int = 0
    reconciliations_pending: int = 0
    itc_amendments_due: int = 0
    gstr9_ready: bool = False
    last_reconciliation_date: Optional[datetime] = None


class DashboardSummary(BaseModel):
    organization_id: UUID
    total_invoices: int = 0
    matched: int = 0
    matched_percentage: float = 0.0
    mismatches: int = 0
    mismatches_percentage: float = 0.0
    missing: int = 0
    missing_percentage: float = 0.0
    risk_distribution: RiskDistribution = Field(default_factory=RiskDistribution)
    high_risk_vendors: List[dict] = Field(default_factory=list)
    compliance: ComplianceStatus = Field(default_factory=ComplianceStatus)
    last_updated: Optional[datetime] = None
