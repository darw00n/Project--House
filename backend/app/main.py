from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import time

from app.core.config import settings
from app.core.database import init_db
from app.api.endpoints import (
    auth,
    projects,
    deliverables,
    raid,
    chat,
    onboarding,
    knowledge,
    audit,
    team,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan events for the application.
    """
    # Startup
    await init_db()
    print("✅ Database initialized")
    yield
    # Shutdown
    print("👋 Application shutting down")


# Create FastAPI app
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="AI-powered agentic project delivery platform for PMO and delivery teams",
    openapi_url=f"{settings.API_V1_PREFIX}/openapi.json",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request timing middleware
@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response


# Health check endpoint
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "version": settings.VERSION,
        "environment": settings.ENVIRONMENT
    }


# Root endpoint
@app.get("/")
async def root():
    return {
        "message": "AI Agentic Project Delivery Platform",
        "version": settings.VERSION,
        "docs": "/docs"
    }


# Include routers
app.include_router(
    auth.router,
    prefix=f"{settings.API_V1_PREFIX}/auth",
    tags=["Authentication"]
)

app.include_router(
    projects.router,
    prefix=f"{settings.API_V1_PREFIX}/projects",
    tags=["Projects"]
)

app.include_router(
    deliverables.router,
    prefix=f"{settings.API_V1_PREFIX}/deliverables",
    tags=["Deliverables"]
)

app.include_router(
    raid.router,
    prefix=f"{settings.API_V1_PREFIX}/raid",
    tags=["RAID Log"]
)

app.include_router(
    chat.router,
    prefix=f"{settings.API_V1_PREFIX}/chat",
    tags=["Chat & AI Agents"]
)

app.include_router(
    onboarding.router,
    prefix=f"{settings.API_V1_PREFIX}/onboarding",
    tags=["Onboarding"]
)

app.include_router(
    knowledge.router,
    prefix=f"{settings.API_V1_PREFIX}/knowledge",
    tags=["Knowledge Base"]
)

app.include_router(
    audit.router,
    prefix=f"{settings.API_V1_PREFIX}/audit",
    tags=["Audit Logs"]
)

app.include_router(
    team.router,
    prefix=f"{settings.API_V1_PREFIX}/team",
    tags=["Team Management"]
)


# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={
            "detail": "Internal server error",
            "error": str(exc) if settings.DEBUG else "An error occurred"
        }
    )
