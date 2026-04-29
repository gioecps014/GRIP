"""
Risk Score model
"""

from sqlalchemy import Column, Numeric, String, DateTime, ForeignKey, Text, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime

from app.database import Base


class RiskScore(Base):
    __tablename__ = "risk_scores"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    reconciliation_id = Column(UUID(as_uuid=True), ForeignKey("reconciliations.id"), nullable=False)
    entity_type = Column(String(50), nullable=False)  # VENDOR, TRANSACTION, TAXPAYER
    entity_id = Column(String(255), nullable=False)  # GSTIN or invoice ID
    entity_name = Column(String(255), nullable=True)
    risk_score = Column(Numeric(5, 2), nullable=False)  # 0-100
    risk_level = Column(String(20), nullable=False)  # LOW, MEDIUM, HIGH, CRITICAL
    filing_risk = Column(Numeric(5, 2), nullable=True)
    mismatch_risk = Column(Numeric(5, 2), nullable=True)
    network_risk = Column(Numeric(5, 2), nullable=True)
    pattern_risk = Column(Numeric(5, 2), nullable=True)
    anomalies = Column(JSON, nullable=True)
    factors = Column(Text, nullable=True)
    calculated_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    reconciliation = relationship("Reconciliation", back_populates="risk_scores")

    def __repr__(self):
        return f"<RiskScore(entity={self.entity_id}, score={self.risk_score}, level={self.risk_level})>"
