"""
Mismatch Pydantic schemas
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from uuid import UUID
from datetime import datetime
from decimal import Decimal


class MismatchResponse(BaseModel):
    id: UUID
    reconciliation_id: UUID
    invoice_id_books: Optional[str] = None
    invoice_id_gstr: Optional[str] = None
    mismatch_type: str
    root_cause: Optional[str] = None
    severity: str
    explanation: Optional[str] = None
    suggested_action: Optional[str] = None
    confidence_score: Optional[Decimal] = None
    resolved: str
    resolved_at: Optional[datetime] = None
    resolution_notes: Optional[str] = None
    resolved_by: Optional[UUID] = None
    created_at: datetime

    class Config:
        from_attributes = True


class MismatchUpdate(BaseModel):
    resolved: str = Field(..., description="PENDING, RESOLVED, DISMISSED")
    resolution_notes: Optional[str] = None


class MismatchListResponse(BaseModel):
    items: List[MismatchResponse]
    total: int
    page: int
    page_size: int
