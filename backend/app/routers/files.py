"""
File upload router
"""

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, status
from sqlalchemy.orm import Session
import structlog
import os
from typing import List

from app.database import get_db
from app.schemas.file_schema import FileUploadResponse
from app.services import file_service
from app.models.user import User
from app.services.auth_service import get_current_user

logger = structlog.get_logger()

router = APIRouter()


@router.post("/upload/books", response_model=FileUploadResponse)
async def upload_books(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Upload books (sales/purchase register)"""
    allowed_types = ["text/csv", "application/vnd.ms-excel", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"]
    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid file type. Allowed: CSV, XLS, XLSX"
        )
    result = await file_service.process_file_upload(
        db, file, current_user.organization_id, "books", current_user.id
    )
    logger.info("Books uploaded", org_id=str(current_user.organization_id), file=file.filename)
    return result


@router.post("/upload/gstr1", response_model=FileUploadResponse)
async def upload_gstr1(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Upload GSTR-1 file"""
    allowed_types = ["text/csv", "application/vnd.ms-excel", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"]
    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid file type. Allowed: CSV, XLS, XLSX"
        )
    result = await file_service.process_file_upload(
        db, file, current_user.organization_id, "gstr1", current_user.id
    )
    logger.info("GSTR-1 uploaded", org_id=str(current_user.organization_id), file=file.filename)
    return result


@router.post("/upload/gstr2b", response_model=FileUploadResponse)
async def upload_gstr2b(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Upload GSTR-2B file"""
    allowed_types = ["text/csv", "application/vnd.ms-excel", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"]
    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid file type. Allowed: CSV, XLS, XLSX"
        )
    result = await file_service.process_file_upload(
        db, file, current_user.organization_id, "gstr2b", current_user.id
    )
    logger.info("GSTR-2B uploaded", org_id=str(current_user.organization_id), file=file.filename)
    return result


@router.post("/upload/gstr3b", response_model=FileUploadResponse)
async def upload_gstr3b(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Upload GSTR-3B file"""
    allowed_types = ["text/csv", "application/vnd.ms-excel", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"]
    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid file type. Allowed: CSV, XLS, XLSX"
        )
    result = await file_service.process_file_upload(
        db, file, current_user.organization_id, "gstr3b", current_user.id
    )
    logger.info("GSTR-3B uploaded", org_id=str(current_user.organization_id), file=file.filename)
    return result


@router.get("/", response_model=List[FileUploadResponse])
def list_files(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List uploaded files"""
    files = file_service.get_organization_files(db, current_user.organization_id, skip, limit)
    return files
