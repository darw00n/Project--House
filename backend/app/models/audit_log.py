import uuid
from sqlalchemy import Column, String, Text, DateTime, ForeignKey, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime

from app.core.database import Base


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("projects.id"), nullable=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)

    # Agent information (if action performed by AI)
    agent_name = Column(String(100), nullable=True)  # e.g., "RAID Agent", "Conversational Agent"
    agent_action = Column(String(255), nullable=True)  # Description of what the agent did

    # Action details
    action_type = Column(String(100), nullable=False)  # CREATE, UPDATE, DELETE, GENERATE
    entity_type = Column(String(100), nullable=False)  # Project, Deliverable, RAIDItem, etc.
    entity_id = Column(UUID(as_uuid=True), nullable=True)

    # Change tracking
    changes = Column(JSON, nullable=True)  # Before/after values
    description = Column(Text, nullable=True)  # Human-readable description

    # Request metadata
    ip_address = Column(String(45), nullable=True)
    user_agent = Column(String(500), nullable=True)

    timestamp = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)

    # Relationships
    project = relationship("Project", back_populates="audit_logs")
    user = relationship("User", back_populates="audit_logs")
