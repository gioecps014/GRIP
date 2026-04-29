"""
Invoice Pydantic schemas
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from uuid import UUID
from datetime import date, datetime
from decimal import Decimal


class InvoiceBase(BaseModel):
    invoice_number: str = Field(..., min_length=1, max_length=255)
    gstin_supplier: str = Field(..., min_length=15, max_length=15)
    gstin_buyer: str = Field(..., min_length=15, max_length=15)
    invoice_date: date
    taxable_value: Decimal = Field(..., ge=0)
    cgst: Decimal = Field(default=0, ge=0)
    sgst: Decimal = Field(default=0, ge=0)
    igst: Decimal = Field(default=0, ge=0)
    total_amount: Decimal = Field(..., ge=0)
    hsn_code: Optional[str] = None
    tax_rate: Optional[Decimal] = None
    source: str = Field(..., description="books, gstr1, gstr2b, gstr3b")
    notes: Optional[str] = None


class InvoiceCreate(InvoiceBase):
    pass


class InvoiceUpdate(BaseModel):
    invoice_number: Optional[str] = None
    gstin_supplier: Optional[str] = None
    gstin_buyer: Optional[str] = None
    invoice_date: Optional[date] = None
    taxable_value: Optional[Decimal] = None
    cgst: Optional[Decimal] = None
    sgst: Optional[Decimal] = None
    igst: Optional[Decimal] = None
    total_amount: Optional[Decimal] = None
    hsn_code: Optional[str] = None
    tax_rate: Optional[Decimal] = None
    source: Optional[str] = None
    notes: Optional[str] = None


class InvoiceResponse(InvoiceBase):
    id: UUID
    total_tax: Decimal
    reconciliation_status: str
    risk_score: Decimal
    created_at: datetime
    updated_at: datetime
    reconciliation_id: Optional[UUID] = None

    class Config:
        from_attributes = True


class InvoiceListResponse(BaseModel):
    items: List[InvoiceResponse]
    total: int
    page: int
    page_size: int
