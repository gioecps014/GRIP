"""
User model
"""

from sqlalchemy import Column, String, Boolean, DateTime, ForeignKey, Enum as SQLEnum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime

from app.database import Base

import enum


class UserRole(str, enum.Enum):
    BUSINESS_USER = "BUSINESS_USER"
    TAX_MANAGER = "TAX_MANAGER"
    CA = "CA"
    CA_ADMIN = "CA_ADMIN"
    GOVT_OFFICIAL = "GOVT_OFFICIAL"
    SUPER_ADMIN = "SUPER_ADMIN"


class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String(255), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    full_name = Column(String(255))
    role = Column(SQLEnum(UserRole), nullable=False, default=UserRole.BUSINESS_USER)
    organization_id = Column(UUID(as_uuid=True), ForeignKey("organizations.id"), nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_login = Column(DateTime, nullable=True)

    # Relationships
    organization = relationship("Organization", back_populates="users")
    audit_events = relationship("AuditEvent", back_populates="user")
    reconciliations = relationship("Reconciliation", back_populates="created_by_user")
    resolved_mismatches = relationship("Mismatch", back_populates="resolved_by_user")
    generated_reports = relationship("Report", back_populates="generated_by_user")

    def __repr__(self):
        return f"<User(id={self.id}, email={self.email}, role={self.role.value})>"
