"""
Reconciliation model
"""

from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Numeric, Text, Enum as SQLEnum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime
import enum

from app.database import Base


class ReconciliationStatus(str, enum.Enum):
    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


class Reconciliation(Base):
    __tablename__ = "reconciliations"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    organization_id = Column(UUID(as_uuid=True), ForeignKey("organizations.id"), nullable=False)
    gstin = Column(String(50), nullable=False, index=True)
    tax_period = Column(String(10), nullable=False, index=True)  # YYYY-MM
    status = Column(SQLEnum(ReconciliationStatus), nullable=False, default=ReconciliationStatus.PENDING)
    matched_count = Column(Integer, default=0)
    mismatch_count = Column(Integer, default=0)
    missing_count = Column(Integer, default=0)
    total_invoices = Column(Integer, default=0)
    processing_time_seconds = Column(Numeric(10, 2), nullable=True)
    run_started = Column(DateTime, nullable=True)
    run_completed = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    created_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)

    # Relationships
    organization = relationship("Organization", back_populates="reconciliations")
    created_by_user = relationship("User", back_populates="reconciliations")
    invoices = relationship("Invoice", back_populates="reconciliation", cascade="all, delete-orphan")
    mismatches = relationship("Mismatch", back_populates="reconciliation")
    risk_scores = relationship("RiskScore", back_populates="reconciliation")
    reports = relationship("Report", back_populates="reconciliation")

    def __repr__(self):
        return f"<Reconciliation(id={self.id}, period={self.tax_period}, status={self.status.value})>"
