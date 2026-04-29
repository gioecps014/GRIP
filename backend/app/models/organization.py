"""
Organization model
"""

from sqlalchemy import Column, String, ARRAY, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime

from app.database import Base


class Organization(Base):
    __tablename__ = "organizations"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(255), nullable=False)
    org_type = Column(String(50), nullable=False)  # BUSINESS, CA_FIRM, GOVERNMENT
    gstin = Column(ARRAY(String), nullable=False, default=[])
    pan = Column(String(20), nullable=True)
    subscription_plan = Column(String(50), nullable=True)
    subscription_start_date = Column(DateTime, nullable=True)
    subscription_end_date = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    users = relationship("User", back_populates="organization", cascade="all, delete-orphan")
    reconciliations = relationship("Reconciliation", back_populates="organization")
    audit_events = relationship("AuditEvent", back_populates="organization")
    risk_scores = relationship("RiskScore", back_populates="organization")
    reports = relationship("Report", back_populates="organization")

    def __repr__(self):
        return f"<Organization(id={self.id}, name={self.name}, type={self.org_type})>"
