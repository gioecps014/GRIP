"""
Mismatch model
"""

from sqlalchemy import Column, String, Text, DateTime, ForeignKey, Numeric, Enum as SQLEnum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime
import enum

from app.database import Base


class MismatchType(str, enum.Enum):
    VALUE = "VALUE"  # Amount mismatch
    GSTIN = "GSTIN"  # GSTIN mismatch
    DATE = "DATE"  # Date mismatch
    RATE = "RATE"  # Tax rate mismatch
    MISSING_IN_BOOKS = "MISSING_IN_BOOKS"
    MISSING_IN_GSTR = "MISSING_IN_GSTR"


class MismatchSeverity(str, enum.Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


class MismatchResolutionStatus(str, enum.Enum):
    PENDING = "PENDING"
    RESOLVED = "RESOLVED"
    DISMISSED = "DISMISSED"


class Mismatch(Base):
    __tablename__ = "mismatches"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    reconciliation_id = Column(UUID(as_uuid=True), ForeignKey("reconciliations.id"), nullable=False)
    invoice_id_books = Column(String(255), nullable=True, index=True)
    invoice_id_gstr = Column(String(255), nullable=True, index=True)
    mismatch_type = Column(SQLEnum(MismatchType), nullable=False)
    root_cause = Column(String(255), nullable=True)
    severity = Column(SQLEnum(MismatchSeverity), nullable=False, default=MismatchSeverity.MEDIUM)
    explanation = Column(Text, nullable=True)
    suggested_action = Column(Text, nullable=True)
    confidence_score = Column(Numeric(3, 2), nullable=True)  # 0.00 to 1.00
    resolved = Column(String(20), nullable=False, default="PENDING")
    resolved_at = Column(DateTime, nullable=True)
    resolution_notes = Column(Text, nullable=True)
    resolved_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    reconciliation = relationship("Reconciliation", back_populates="mismatches")
    invoice = relationship("Invoice", back_populates="mismatches")
    resolved_by_user = relationship("User", back_populates="resolved_mismatches")

    def __repr__(self):
        return f"<Mismatch(id={self.id}, type={self.mismatch_type.value}, severity={self.severity.value})>"
