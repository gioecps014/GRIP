"""
File upload and processing service
"""

import os
import csv
import asyncio
import pandas as pd
from typing import Optional, Dict, Any
from sqlalchemy.orm import Session
from datetime import datetime
import structlog
import uuid

from app.database import get_db
from app.models.invoice import Invoice
from app.models.reconciliation import Reconciliation
from app.config import settings

logger = structlog.get_logger()

UPLOAD_DIR = "/tmp/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


async def process_file_upload(
    db: Session,
    file,
    org_id: str,
    file_type: str,
    uploaded_by: str
) -> Dict[str, Any]:
    """
    Process uploaded file (CSV/Excel) and extract invoice data
    """
    # Save file temporarily
    file_ext = os.path.splitext(file.filename)[1].lower()
    temp_filename = f"{uuid.uuid4()}{file_ext}"
    temp_path = os.path.join(UPLOAD_DIR, temp_filename)
    
    content = await file.read()
    with open(temp_path, "wb") as f:
        f.write(content)
    
    # Parse file
    try:
        if file_ext == ".csv":
            df = pd.read_csv(temp_path)
        elif file_ext in ['.xlsx', '.xls']:
            df = pd.read_excel(temp_path)
        else:
            raise ValueError(f"Unsupported file type: {file_ext}")
    except Exception as e:
        logger.error("File parsing failed", error=str(e), file=file.filename)
        os.remove(temp_path)
        raise ValueError(f"Failed to parse file: {str(e)}")
    
    # Standardize column names
    df = standardize_columns(df)
    
    # Validate required columns
    required_cols = {"invoice_number", "gstin_supplier", "gstin_buyer", "invoice_date", "total_amount"}
    missing = required_cols - set(df.columns.str.lower())
    if missing:
        os.remove(temp_path)
        raise ValueError(f"Missing required columns: {missing}")
    
    # Convert to standard format
    invoices = []
    for _, row in df.iterrows():
        try:
            inv = parse_invoice_row(row, file_type, org_id)
            if inv:
                invoices.append(inv)
        except Exception as e:
            logger.warning("Row parsing failed", row=row.to_dict(), error=str(e))
            continue
    
    # Bulk insert
    if invoices:
        db.bulk_save_objects(invoices)
        db.commit()
        for inv in invoices:
            db.refresh(inv)
    
    # Cleanup
    os.remove(temp_path)
    
    logger.info("File processed", filename=file.filename, records=len(invoices), type=file_type)
    
    return {
        "file_id": temp_filename,
        "filename": file.filename,
        "file_size": len(content),
        "content_type": file.content_type,
        "uploaded_at": datetime.utcnow(),
        "records_ingested": len(invoices),
        "status": "success"
    }


def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Standardize column names to lowercase, strip spaces"""
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
    return df


def parse_invoice_row(row: pd.Series, source: str, org_id: str) -> Optional[Invoice]:
    """Parse a single row into an Invoice object"""
    # Map common column variations
    col_map = {
        "invoice_number": ["invoice_number", "invoice_no", "inv_no", "bill_no"],
        "gstin_supplier": ["gstin_supplier", "gstin", "supplier_gstin", "vendor_gstin"],
        "gstin_buyer": ["gstin_buyer", "buyer_gstin", "recipient_gstin"],
        "invoice_date": ["invoice_date", "date", "bill_date", "invoice_dt"],
        "taxable_value": ["taxable_value", "taxable_amount", "amount", "value"],
        "cgst": ["cgst", "cgst_amount"],
        "sgst": ["sgst", "sgst_amount"],
        "igst": ["igst", "igst_amount"],
        "total_amount": ["total_amount", "total", "invoice_value", "gross_amount"],
        "hsn_code": ["hsn_code", "hsn", "sac"],
        "tax_rate": ["tax_rate", "rate", "tax_percentage"],
    }
    
    data = {}
    for key, aliases in col_map.items():
        for alias in aliases:
            if alias in row.index:
                val = row[alias]
                if pd.notna(val):
                    data[key] = val
                break
    
    # Required fields
    if not all(k in data for k in ["invoice_number", "gstin_supplier", "gstin_buyer", "invoice_date", "total_amount"]):
        return None
    
    # Parse date
    try:
        if isinstance(data["invoice_date"], str):
            from dateutil import parser
            inv_date = parser.parse(data["invoice_date"]).date()
        else:
            inv_date = data["invoice_date"].date()
    except:
        logger.warning("Date parsing failed", date=data["invoice_date"])
        return None
    
    # Parse amounts
    try:
        taxable = float(data.get("taxable_value", data["total_amount"]))
        total = float(data["total_amount"])
        cgst = float(data.get("cgst", 0))
        sgst = float(data.get("sgst", 0))
        igst = float(data.get("igst", 0))
        tax_rate = float(data.get("tax_rate", 0))
    except (ValueError, TypeError):
        logger.warning("Amount parsing failed", row=data)
        return None
    
    return Invoice(
        invoice_number=str(data["invoice_number"]).strip(),
        gstin_supplier=str(data["gstin_supplier"]).strip().upper(),
        gstin_buyer=str(data["gstin_buyer"]).strip().upper(),
        invoice_date=inv_date,
        taxable_value=taxable,
        cgst=cgst,
        sgst=sgst,
        igst=igst,
        total_tax=cgst + sgst + igst,
        total_amount=total,
        hsn_code=str(data.get("hsn_code", "")).strip() if data.get("hsn_code") else None,
        tax_rate=tax_rate if tax_rate else None,
        source=source,
        reconciliation_status="PENDING",
        risk_score=0,
    )


def get_organization_files(db: Session, org_id: str, skip: int = 0, limit: int = 100):
    """Get list of uploaded files for an organization"""
    # This would typically query a file tracking table
    # For now, return empty list
    return []
