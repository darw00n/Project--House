import uuid
from sqlalchemy import Column, String, Text, DateTime, Enum, Date, ForeignKey, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime
import enum

from app.core.database import Base


class ProjectStatus(str, enum.Enum):
    DRAFT = "draft"
    ACTIVE = "active"
    ON_HOLD = "on_hold"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class ProjectPhase(str, enum.Enum):
    PREPARE = "prepare"
    IMAGINE = "imagine"
    BUILD = "build"
    TEST = "test"
    RUN = "run"


class Methodology(str, enum.Enum):
    AGILE = "agile"
    WATERFALL = "waterfall"
    HYBRID = "hybrid"


class Project(Base):
    __tablename__ = "projects"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    client_name = Column(String(255), nullable=False)
    methodology = Column(Enum(Methodology), default=Methodology.AGILE, nullable=False)
    status = Column(Enum(ProjectStatus), default=ProjectStatus.DRAFT, nullable=False)
    phase = Column(Enum(ProjectPhase), default=ProjectPhase.PREPARE, nullable=False)

    start_date = Column(Date, nullable=True)
    end_date = Column(Date, nullable=True)

    # AI initialization data
    initialization_data = Column(JSON, nullable=True)  # Stores SOW, RFP, vision data
    ai_generated_setup = Column(JSON, nullable=True)  # AI-generated deliverables, team structure

    # Project metrics
    health_score = Column(String(50), default="green", nullable=True)
    completion_percentage = Column(String(10), default="0%", nullable=True)

    created_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    creator = relationship("User", back_populates="created_projects", foreign_keys=[created_by])
    deliverables = relationship("Deliverable", back_populates="project", cascade="all, delete-orphan")
    raid_items = relationship("RAIDItem", back_populates="project", cascade="all, delete-orphan")
    team_members = relationship("TeamMember", back_populates="project", cascade="all, delete-orphan")
    audit_logs = relationship("AuditLog", back_populates="project", cascade="all, delete-orphan")
    knowledge_documents = relationship("KnowledgeDocument", back_populates="project", cascade="all, delete-orphan")
    onboarding_sessions = relationship("OnboardingSession", back_populates="project", cascade="all, delete-orphan")
