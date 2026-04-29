"""
Invoice model
"""

from sqlalchemy import Column, String, Numeric, Date, DateTime, ForeignKey, Integer, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime

from app.database import Base


class Invoice(Base):
    __tablename__ = "invoices"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    invoice_number = Column(String(255), nullable=False, index=True)
    gstin_supplier = Column(String(50), nullable=False, index=True)
    gstin_buyer = Column(String(50), nullable=False, index=True)
    invoice_date = Column(Date, nullable=False, index=True)
    taxable_value = Column(Numeric(15, 2), nullable=False)
    cgst = Column(Numeric(15, 2), default=0)
    sgst = Column(Numeric(15, 2), default=0)
    igst = Column(Numeric(15, 2), default=0)
    total_tax = Column(Numeric(15, 2), default=0)
    total_amount = Column(Numeric(15, 2), nullable=False)
    hsn_code = Column(String(20), nullable=True)
    tax_rate = Column(Numeric(5, 2), nullable=True)
    source = Column(String(50), nullable=False)  # books, gstr1, gstr2b, gstr3b
    reconciliation_status = Column(String(50), default="PENDING", index=True)
    risk_score = Column(Numeric(5, 2), default=0)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    reconciliation_id = Column(UUID(as_uuid=True), ForeignKey("reconciliations.id"), nullable=True)
    reconciliation = relationship("Reconciliation", back_populates="invoices")
    mismatches = relationship("Mismatch", back_populates="invoice")

    __table_args__ = (
        # Unique constraint per reconciliation to prevent duplicates
        # (same invoice number, supplier, date within same reconciliation)
    )

    def __repr__(self):
        return f"<Invoice(id={self.invoice_number}, gstin={self.gstin_supplier}, amount={self.total_amount})>"
