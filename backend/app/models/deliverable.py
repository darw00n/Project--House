import uuid
from sqlalchemy import Column, String, Text, DateTime, Enum, Boolean, Float, ForeignKey, Date, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime
import enum

from app.core.database import Base


class DeliverableStatus(str, enum.Enum):
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    REVIEW = "review"
    COMPLETED = "completed"


class Deliverable(Base):
    __tablename__ = "deliverables"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("projects.id"), nullable=False)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)

    # Phase alignment
    phase = Column(String(50), nullable=False)  # prepare, imagine, build, test, run

    # Content and generation
    content = Column(Text, nullable=True)
    ai_generated = Column(Boolean, default=False)
    template_used = Column(String(255), nullable=True)

    # Quality and acceptance
    acceptance_criteria = Column(JSON, nullable=True)  # List of criteria objects
    quality_score = Column(Float, nullable=True)  # 0-100
    dor_met = Column(Boolean, default=False)  # Definition of Ready
    dod_met = Column(Boolean, default=False)  # Definition of Done
    quality_feedback = Column(JSON, nullable=True)  # AI-generated feedback

    # Status and assignment
    status = Column(Enum(DeliverableStatus), default=DeliverableStatus.NOT_STARTED)
    assigned_to = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    due_date = Column(Date, nullable=True)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    completed_at = Column(DateTime, nullable=True)

    # Relationships
    project = relationship("Project", back_populates="deliverables")
    assignee = relationship("User", back_populates="assigned_deliverables")
