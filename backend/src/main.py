from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import settings
from .api import tasks
from .api.chat import router as chat_router
from .api.orchestrator import router as orchestrator_router
from .api.auth import router as auth_router
from contextlib import asynccontextmanager
from .database.connection import async_engine
from sqlmodel import SQLModel
from .models import *
import logging
import os

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan events"""
    # Startup
    logger.info("Initializing database...")
    try:
        # Create tables
        async with async_engine.begin() as conn:
            await conn.run_sync(SQLModel.metadata.create_all)
        logger.info("Database initialized successfully.")
    except Exception as e:
        logger.error(f"Error initializing database: {str(e)}")
        raise
    yield
    # Shutdown
    logger.info("Shutting down...")
    await async_engine.dispose()

# Create FastAPI app with lifespan
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="A task management API with user isolation and JWT authentication",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware to allow requests from the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:8000", "http://127.0.0.1:3000", "http://127.0.0.1:8000", "https://*.vercel.app", "*"],  # Allow Vercel domains and all origins for now
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(tasks.router, prefix="/api", tags=["tasks"])
app.include_router(chat_router, prefix="/api", tags=["chat"])
app.include_router(orchestrator_router, prefix="/api", tags=["orchestrator"])
app.include_router(auth_router, tags=["auth"])

@app.get("/",
         summary="API Root",
         description="Welcome to the Task Manager API")
def read_root():
    """Root endpoint returning API information."""
    return {"message": "Task Manager API", "version": settings.VERSION}

@app.get("/health",
         summary="Health Check",
         description="Check the health status of the API")
def health_check():
    """Health check endpoint returning API status."""
    return {"status": "healthy", "version": settings.VERSION}