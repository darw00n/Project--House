from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List, Optional
from pydantic import BaseModel
from datetime import date

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.models.project import Project, ProjectStatus, ProjectPhase, Methodology
from app.agents.conversational_agent import ConversationalAgent
from app.services.knowledge_base_service import knowledge_base_service

router = APIRouter()


# Pydantic schemas
class ProjectCreate(BaseModel):
    name: str
    description: Optional[str] = None
    client_name: str
    methodology: Methodology
    start_date: Optional[date] = None
    end_date: Optional[date] = None


class ProjectResponse(BaseModel):
    id: str
    name: str
    description: Optional[str]
    client_name: str
    methodology: Methodology
    status: ProjectStatus
    phase: ProjectPhase
    start_date: Optional[date]
    end_date: Optional[date]
    health_score: Optional[str]
    completion_percentage: Optional[str]

    class Config:
        from_attributes = True


class ProjectInitializeRequest(BaseModel):
    sow_file_id: Optional[str] = None
    rfp_file_id: Optional[str] = None
    vision_text: Optional[str] = None
    methodology: Methodology = Methodology.AGILE


@router.post("", response_model=ProjectResponse, status_code=status.HTTP_201_CREATED)
async def create_project(
    project_data: ProjectCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Create a new project."""
    new_project = Project(
        **project_data.dict(),
        created_by=current_user.id,
        status=ProjectStatus.DRAFT
    )

    db.add(new_project)
    await db.commit()
    await db.refresh(new_project)

    return new_project


@router.get("", response_model=List[ProjectResponse])
async def list_projects(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """List all projects."""
    result = await db.execute(select(Project))
    projects = result.scalars().all()
    return projects


@router.get("/{project_id}", response_model=ProjectResponse)
async def get_project(
    project_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get a specific project."""
    result = await db.execute(
        select(Project).where(Project.id == project_id)
    )
    project = result.scalar_one_or_none()

    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )

    return project


@router.post("/{project_id}/initialize")
async def initialize_project(
    project_id: str,
    init_data: ProjectInitializeRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Initialize project using AI wizard.
    Analyzes SOW, RFP, and vision to generate project setup.
    """
    # Get project
    result = await db.execute(
        select(Project).where(Project.id == project_id)
    )
    project = result.scalar_one_or_none()

    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )

    # This would integrate with the knowledge base and AI agents
    # For prototype, return a mock response
    ai_generated_setup = {
        "deliverables": [
            {"name": "Project Charter", "phase": "prepare", "description": "Define project scope and objectives"},
            {"name": "Requirements Document", "phase": "prepare", "description": "Gather and document requirements"},
            {"name": "Architecture Design", "phase": "imagine", "description": "Design system architecture"},
            {"name": "Technical Specifications", "phase": "imagine", "description": "Detailed technical specs"},
            {"name": "Development", "phase": "build", "description": "Code implementation"},
            {"name": "Unit Tests", "phase": "test", "description": "Automated testing"},
            {"name": "Deployment Plan", "phase": "run", "description": "Production deployment strategy"},
        ],
        "team_structure": [
            {"role": "Project Manager", "count": 1},
            {"role": "Tech Lead", "count": 1},
            {"role": "Developer", "count": 4},
            {"role": "QA Engineer", "count": 2},
        ],
        "governance": {
            "meeting_frequency": "weekly",
            "reporting_structure": "PM -> Client Stakeholder",
            "decision_making": "Consensus-based"
        }
    }

    project.ai_generated_setup = ai_generated_setup
    project.initialization_data = init_data.dict()
    await db.commit()

    return {
        "message": "Project initialized successfully",
        "setup": ai_generated_setup
    }


@router.put("/{project_id}", response_model=ProjectResponse)
async def update_project(
    project_id: str,
    project_data: ProjectCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Update a project."""
    result = await db.execute(
        select(Project).where(Project.id == project_id)
    )
    project = result.scalar_one_or_none()

    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )

    for key, value in project_data.dict().items():
        setattr(project, key, value)

    await db.commit()
    await db.refresh(project)

    return project
