"""
MCP (Model Context Protocol) Server for Todo AI Chatbot

This module implements the 5 required tools using FastAPI, SQLModel, and Neon PostgreSQL:
- add_task
- list_tasks
- complete_task
- delete_task
- update_task

The server is compatible with the OpenAI Agents SDK so the TaskAgent can call these tools.
"""

from typing import List, Optional
from fastapi import FastAPI, HTTPException, Depends
from sqlmodel import select, update, delete, Session as SyncSession
from sqlalchemy.exc import IntegrityError
from contextlib import asynccontextmanager
import uvicorn
import logging

from .models.task import Task, TaskCreate, TaskUpdate, TaskPublic
from .database.connection import sync_engine
from .config import settings

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Global variable to hold the database engine
engine = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifecycle manager for the application."""
    global engine
    engine = sync_engine
    logger.info("Starting MCP server...")
    yield
    logger.info("Shutting down MCP server...")


# Create FastAPI app
app = FastAPI(
    title="Todo AI Chatbot MCP Server",
    description="MCP server implementing task management tools for AI agents",
    version="1.0.0",
    lifespan=lifespan
)


def get_sync_session():
    """Dependency to get synchronous database session."""
    with SyncSession(engine) as session:
        yield session


@app.post("/tools/add_task")
def add_task(user_id: str, title: str, description: Optional[str] = None):
    """
    Creates a task in Neon DB.

    Args:
        user_id: ID of the user creating the task
        title: Title of the task
        description: Optional description of the task

    Returns:
        TaskPublic: The created task
    """
    try:
        with SyncSession(engine) as session:
            # Create a new task
            task_data = TaskCreate(title=title, description=description)
            task = Task(**task_data.dict(), user_id=user_id)

            session.add(task)
            session.commit()
            session.refresh(task)

            logger.info(f"Added task {task.id} for user {user_id}")
            return task

    except IntegrityError as e:
        session.rollback()
        logger.error(f"Integrity error when adding task: {str(e)}")
        raise HTTPException(status_code=400, detail="Error creating task")

    except Exception as e:
        logger.error(f"Unexpected error when adding task: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@app.get("/tools/list_tasks")
def list_tasks(user_id: str, status: Optional[str] = None):
    """
    Fetches tasks (all/pending/completed) for a specific user.

    Args:
        user_id: ID of the user whose tasks to fetch
        status: Filter by status ('all', 'pending', 'completed'). Defaults to 'all'.

    Returns:
        List[TaskPublic]: List of tasks matching the criteria
    """
    try:
        with SyncSession(engine) as session:
            # Build query based on status filter
            query = select(Task).where(Task.user_id == user_id)

            if status and status.lower() != 'all':
                if status.lower() == 'pending':
                    query = query.where(Task.is_completed == False)
                elif status.lower() == 'completed':
                    query = query.where(Task.is_completed == True)

            # Execute query
            tasks = session.exec(query).all()

            logger.info(f"Fetched {len(tasks)} tasks for user {user_id} with status filter: {status}")
            return tasks

    except Exception as e:
        logger.error(f"Error listing tasks for user {user_id}: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@app.post("/tools/complete_task")
def complete_task(user_id: str, task_id: str):
    """
    Marks a specific task as completed.

    Args:
        user_id: ID of the user owning the task
        task_id: ID of the task to complete

    Returns:
        TaskPublic: The updated task
    """
    try:
        with SyncSession(engine) as session:
            # Find the task
            task = session.exec(
                select(Task).where(Task.id == task_id).where(Task.user_id == user_id)
            ).first()

            if not task:
                logger.warning(f"Task {task_id} not found for user {user_id}")
                raise HTTPException(status_code=404, detail="Task not found")

            # Update task as completed
            task.is_completed = True
            session.add(task)
            session.commit()
            session.refresh(task)

            logger.info(f"Completed task {task_id} for user {user_id}")
            return task

    except HTTPException:
        raise

    except Exception as e:
        logger.error(f"Error completing task {task_id} for user {user_id}: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@app.post("/tools/delete_task")
def delete_task(user_id: str, task_id: str):
    """
    Permanently deletes a task.

    Args:
        user_id: ID of the user owning the task
        task_id: ID of the task to delete

    Returns:
        dict: Confirmation message
    """
    try:
        with SyncSession(engine) as session:
            # Find the task
            task = session.exec(
                select(Task).where(Task.id == task_id).where(Task.user_id == user_id)
            ).first()

            if not task:
                logger.warning(f"Task {task_id} not found for user {user_id}")
                raise HTTPException(status_code=404, detail="Task not found")

            # Delete the task
            session.delete(task)
            session.commit()

            logger.info(f"Deleted task {task_id} for user {user_id}")
            return {"message": f"Task {task_id} deleted successfully"}

    except HTTPException:
        raise

    except Exception as e:
        logger.error(f"Error deleting task {task_id} for user {user_id}: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@app.post("/tools/update_task")
def update_task(user_id: str, task_id: str, title: Optional[str] = None, description: Optional[str] = None):
    """
    Updates title/description of a task.

    Args:
        user_id: ID of the user owning the task
        task_id: ID of the task to update
        title: New title (optional)
        description: New description (optional)

    Returns:
        TaskPublic: The updated task
    """
    try:
        with SyncSession(engine) as session:
            # Find the task
            task = session.exec(
                select(Task).where(Task.id == task_id).where(Task.user_id == user_id)
            ).first()

            if not task:
                logger.warning(f"Task {task_id} not found for user {user_id}")
                raise HTTPException(status_code=404, detail="Task not found")

            # Update task fields if provided
            update_data = {}
            if title is not None:
                update_data["title"] = title
            if description is not None:
                update_data["description"] = description

            if update_data:
                # Use SQLModel's update mechanism
                stmt = (
                    update(Task)
                    .where(Task.id == task_id)
                    .where(Task.user_id == user_id)
                    .values(**update_data)
                )
                session.exec(stmt)
                session.commit()

                # Refresh the task to get updated data
                updated_task = session.exec(
                    select(Task).where(Task.id == task_id).where(Task.user_id == user_id)
                ).first()

                logger.info(f"Updated task {task_id} for user {user_id}")
                return updated_task
            else:
                # No updates provided, return current task
                return task

    except HTTPException:
        raise

    except Exception as e:
        logger.error(f"Error updating task {task_id} for user {user_id}: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@app.get("/")
def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "MCP Server"}


@app.get("/openapi.json")
def get_openapi():
    """OpenAPI specification endpoint."""
    from fastapi.openapi.utils import get_openapi

    return get_openapi(
        title="Todo AI Chatbot MCP Server",
        version="1.0.0",
        description="MCP server implementing task management tools for AI agents",
        routes=app.routes,
    )


# For development/testing purposes
if __name__ == "__main__":
    uvicorn.run(
        "mcp_server:app",
        host="0.0.0.0",
        port=8001,
        reload=True,
        log_level="info"
    )