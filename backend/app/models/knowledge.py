import uuid
from sqlalchemy import Column, String, DateTime, ForeignKey, JSON, Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime

from app.core.database import Base


class KnowledgeDocument(Base):
    __tablename__ = "knowledge_documents"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("projects.id"), nullable=False)

    # Document information
    title = Column(String(255), nullable=False)
    document_type = Column(String(100), nullable=False)  # SOW, RFP, Transcript, Template, etc.
    file_path = Column(String(500), nullable=True)  # Path in MinIO
    file_size = Column(Integer, nullable=True)  # In bytes

    # Vector database reference
    vector_id = Column(String(255), nullable=True)  # Reference to ChromaDB collection
    embedding_status = Column(String(50), default="pending")  # pending, completed, failed

    # Metadata
    metadata = Column(JSON, nullable=True)  # Custom metadata (author, date, tags, etc.)
    content_preview = Column(String(500), nullable=True)  # First 500 chars

    # Upload information
    uploaded_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    uploaded_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    project = relationship("Project", back_populates="knowledge_documents")
    uploader = relationship("User")
