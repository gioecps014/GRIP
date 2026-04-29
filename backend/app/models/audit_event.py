"""
Immutable Audit Event model (blockchain-style hash chain)
"""

from sqlalchemy import Column, String, Text, DateTime, ForeignKey, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime
import hashlib
import json

from app.database import Base


class AuditEvent(Base):
    __tablename__ = "audit_events"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    user_email = Column(String(255), nullable=False)
    organization_id = Column(UUID(as_uuid=True), ForeignKey("organizations.id"), nullable=False)
    action_type = Column(String(100), nullable=False)
    table_name = Column(String(100), nullable=True)
    record_id = Column(String(255), nullable=True)
    old_value = Column(JSON, nullable=True)
    new_value = Column(JSON, nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow, nullable=False)
    ip_address = Column(String(50), nullable=True)
    user_agent = Column(Text, nullable=True)
    digital_signature = Column(String(256), nullable=True)
    previous_hash = Column(String(256), nullable=True)
    current_hash = Column(String(256), nullable=True)
    hash_chain_position = Column(String(100), nullable=True)
    is_tampered = Column(String(20), default="FALSE", nullable=False)
    tamper_detected_at = Column(DateTime, nullable=True)

    # Relationships
    user = relationship("User", back_populates="audit_events")
    organization = relationship("Organization", back_populates="audit_events")

    def compute_hash(self) -> str:
        """Compute SHA-256 hash of this audit event"""
        data = {
            "id": str(self.id),
            "user_id": str(self.user_id),
            "action_type": self.action_type,
            "table_name": self.table_name,
            "record_id": self.record_id,
            "old_value": self.old_value,
            "new_value": self.new_value,
            "timestamp": self.timestamp.isoformat() if self.timestamp else None,
            "previous_hash": self.previous_hash,
        }
        data_str = json.dumps(data, sort_keys=True, default=str)
        return hashlib.sha256(data_str.encode()).hexdigest()

    def __repr__(self):
        return f"<AuditEvent(id={self.id}, action={self.action_type}, user={self.user_email})>"
