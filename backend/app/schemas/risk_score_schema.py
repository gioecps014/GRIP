"""
Risk Score Pydantic schemas
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Any
from uuid import UUID
from datetime import datetime
from decimal import Decimal


class RiskScoreResponse(BaseModel):
    id: UUID
    reconciliation_id: UUID
    entity_type: str
    entity_id: str
    entity_name: Optional[str] = None
    risk_score: Decimal
    risk_level: str
    filing_risk: Optional[Decimal] = None
    mismatch_risk: Optional[Decimal] = None
    network_risk: Optional[Decimal] = None
    pattern_risk: Optional[Decimal] = None
    anomalies: Optional[Any] = None
    factors: Optional[str] = None
    calculated_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class RiskScoreListResponse(BaseModel):
    items: List[RiskScoreResponse]
    total: int
    page: int
    page_size: int
