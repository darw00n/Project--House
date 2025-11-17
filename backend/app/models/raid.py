import uuid
from sqlalchemy import Column, String, Text, DateTime, Enum, Boolean, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime
import enum

from app.core.database import Base


class RAIDType(str, enum.Enum):
    RISK = "risk"
    ASSUMPTION = "assumption"
    ISSUE = "issue"
    DEPENDENCY = "dependency"


class RAIDSeverity(str, enum.Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class RAIDStatus(str, enum.Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    MITIGATED = "mitigated"
    CLOSED = "closed"


class RAIDItem(Base):
    __tablename__ = "raid_items"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("projects.id"), nullable=False)

    type = Column(Enum(RAIDType), nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)

    severity = Column(Enum(RAIDSeverity), default=RAIDSeverity.MEDIUM, nullable=False)
    status = Column(Enum(RAIDStatus), default=RAIDStatus.OPEN, nullable=False)

    # AI-related fields
    ai_suggested = Column(Boolean, default=False)
    ai_confidence = Column(String(10), nullable=True)  # e.g., "0.85"
    source = Column(String(255), nullable=True)  # e.g., "Teams Transcript", "User Input"
    source_reference = Column(Text, nullable=True)  # Link or excerpt

    # Ownership
    owner_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    closed_at = Column(DateTime, nullable=True)

    # Relationships
    project = relationship("Project", back_populates="raid_items")
    owner = relationship("User")
