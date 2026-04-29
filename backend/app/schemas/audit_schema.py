"""
Audit Event Pydantic schemas
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Any
from uuid import UUID
from datetime import datetime


class AuditEventResponse(BaseModel):
    id: UUID
    user_id: UUID
    user_email: str
    organization_id: UUID
    action_type: str
    table_name: Optional[str] = None
    record_id: Optional[str] = None
    old_value: Optional[Any] = None
    new_value: Optional[Any] = None
    timestamp: datetime
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None
    digital_signature: Optional[str] = None
    previous_hash: Optional[str] = None
    current_hash: Optional[str] = None
    hash_chain_position: Optional[str] = None
    is_tampered: str
    tamper_detected_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class AuditEventListResponse(BaseModel):
    items: List[AuditEventResponse]
    total: int
    page: int
    page_size: int
