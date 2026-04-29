"""
Report Pydantic schemas
"""

from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID
from datetime import datetime


class ReportCreate(BaseModel):
    reconciliation_id: UUID
    report_type: str
    file_format: str = Field(..., description="PDF, XLSX, CSV")


class ReportResponse(BaseModel):
    id: UUID
    reconciliation_id: UUID
    organization_id: UUID
    report_type: str
    file_path: Optional[str] = None
    file_size_bytes: Optional[int] = None
    file_format: str
    generated_by: UUID
    generated_at: datetime
    download_count: int
    last_downloaded_at: Optional[datetime] = None
    expires_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class ReportListResponse(BaseModel):
    items: List[ReportResponse]
    total: int
    page: int
    page_size: int
