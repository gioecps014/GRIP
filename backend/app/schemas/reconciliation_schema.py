"""
Reconciliation Pydantic schemas
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from uuid import UUID
from datetime import datetime
from decimal import Decimal


class ReconciliationCreate(BaseModel):
    gstin: str = Field(..., min_length=15, max_length=15)
    tax_period: str = Field(..., description="YYYY-MM format")
    invoice_files: Optional[List[str]] = Field(default_factory=list)


class ReconciliationResponse(BaseModel):
    id: UUID
    organization_id: UUID
    gstin: str
    tax_period: str
    status: str
    matched_count: int
    mismatch_count: int
    missing_count: int
    total_invoices: int
    processing_time_seconds: Optional[Decimal] = None
    run_started: Optional[datetime] = None
    run_completed: Optional[datetime] = None
    created_at: datetime
    created_by: UUID

    class Config:
        from_attributes = True


class ReconciliationSummary(BaseModel):
    id: UUID
    gstin: str
    tax_period: str
    status: str
    total_invoices: int
    matched: int
    matched_percentage: float
    mismatches: int
    mismatches_percentage: float
    missing: int
    missing_percentage: float
    processing_time_seconds: Optional[Decimal] = None
    run_completed: Optional[datetime] = None

    class Config:
        from_attributes = True


class ReconciliationStatusUpdate(BaseModel):
    status: str = Field(..., description="PENDING, IN_PROGRESS, COMPLETED, FAILED")
