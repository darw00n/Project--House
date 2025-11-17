import uuid
from sqlalchemy import Column, String, DateTime, Enum, ForeignKey, Integer, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime
import enum

from app.core.database import Base


class OnboardingSessionStatus(str, enum.Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    EXPIRED = "expired"


class OnboardingSession(Base):
    __tablename__ = "onboarding_sessions"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("projects.id"), nullable=False)
    team_member_id = Column(UUID(as_uuid=True), ForeignKey("team_members.id"), nullable=False)

    # Access token for secure link
    token = Column(String(255), unique=True, nullable=False, index=True)

    # Onboarding content
    steps = Column(JSON, nullable=True)  # List of onboarding steps with content
    current_step = Column(Integer, default=0, nullable=False)

    status = Column(
        Enum(OnboardingSessionStatus),
        default=OnboardingSessionStatus.PENDING,
        nullable=False
    )

    # Progress tracking
    completion_percentage = Column(Integer, default=0)
    interactions = Column(JSON, nullable=True)  # Track user interactions with AI

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    expires_at = Column(DateTime, nullable=False)
    completed_at = Column(DateTime, nullable=True)
    last_accessed = Column(DateTime, nullable=True)

    # Relationships
    project = relationship("Project", back_populates="onboarding_sessions")
    team_member = relationship("TeamMember", back_populates="onboarding_sessions")
