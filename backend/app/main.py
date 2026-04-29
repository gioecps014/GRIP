"""
GRIP - GST Reconciliation Intelligence Platform
Main FastAPI application entry point
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import structlog

from app.config import settings
from app.routers import auth, users, files, reconciliations, mismatches, risk, graph, reports, audit, dashboard
from app.database import engine, Base
from app.workers.celery_app import celery_app

# Configure structured logging
structlog.configure(
    processors=[
        structlog.stdlib.add_log_level,
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.JSONRenderer(),
    ],
    logger_factory=structlog.stdlib.LoggerFactory(),
    wrapper_class=structlog.stdlib.BoundLogger,
    cache_logger_on_first_use=True,
)

logger = structlog.get_logger()

# Create FastAPI app
app = FastAPI(
    title="GRIP - GST Reconciliation Intelligence Platform",
    description="Enterprise-grade GST reconciliation with graph-based intelligence",
    version="1.0.0",
    docs_url="/api/v1/docs",
    redoc_url="/api/v1/redoc",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health check endpoint
@app.get("/health", include_in_schema=False)
async def health_check():
    return JSONResponse(
        status_code=200,
        content={"status": "healthy", "service": "GRIP API", "version": "1.0.0"}
    )

@app.get("/", include_in_schema=False)
async def root():
    return {
        "service": "GRIP - GST Reconciliation Intelligence Platform",
        "version": "1.0.0",
        "status": "running",
        "docs": "/api/v1/docs",
        "health": "/health"
    }

# Include routers
app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(users.router, prefix="/api/v1/users", tags=["users"])
app.include_router(files.router, prefix="/api/v1/files", tags=["files"])
app.include_router(reconciliations.router, prefix="/api/v1/reconciliations", tags=["reconciliations"])
app.include_router(mismatches.router, prefix="/api/v1/mismatches", tags=["mismatches"])
app.include_router(risk.router, prefix="/api/v1/risk", tags=["risk"])
app.include_router(graph.router, prefix="/api/v1/graph", tags=["graph"])
app.include_router(reports.router, prefix="/api/v1/reports", tags=["reports"])
app.include_router(audit.router, prefix="/api/v1/audit", tags=["audit"])
app.include_router(dashboard.router, prefix="/api/v1/dashboard", tags=["dashboard"])

# Lifespan events
@app.on_event("startup")
async def startup_event():
    logger.info("GRIP API starting up", version="1.0.0")
    # Create tables if they don't exist
    Base.metadata.create_all(bind=engine)
    logger.info("Database tables created/verified")

@app.on_event("shutdown")
async def shutdown_event():
    logger.info("GRIP API shutting down")
