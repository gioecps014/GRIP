"""
Organization Pydantic schemas
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from uuid import UUID
from datetime import datetime


class OrganizationBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    org_type: str = Field(..., description="BUSINESS, CA_FIRM, or GOVERNMENT")
    gstin: List[str] = Field(default_factory=list)
    pan: Optional[str] = None


class OrganizationCreate(OrganizationBase):
    subscription_plan: Optional[str] = None


class OrganizationResponse(OrganizationBase):
    id: UUID
    subscription_plan: Optional[str] = None
    subscription_start_date: Optional[datetime] = None
    subscription_end_date: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class OrganizationUpdate(BaseModel):
    name: Optional[str] = None
    org_type: Optional[str] = None
    gstin: Optional[List[str]] = None
    pan: Optional[str] = None
    subscription_plan: Optional[str] = None
