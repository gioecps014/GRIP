"""
File Upload Pydantic schemas
"""

from pydantic import BaseModel
from typing import Optional, List
from uuid import UUID
from datetime import datetime


class FileUploadResponse(BaseModel):
    file_id: str
    filename: str
    file_size: int
    content_type: str
    uploaded_at: datetime
    records_ingested: Optional[int] = None
    status: str


class FileListResponse(BaseModel):
    items: List[FileUploadResponse]
    total: int
