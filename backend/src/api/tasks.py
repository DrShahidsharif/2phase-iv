from fastapi import APIRouter, Depends, HTTPException, status
from typing import List, Optional
from sqlmodel.ext.asyncio.session import AsyncSession
from ..database.connection import get_async_session
from ..models.task import Task, TaskCreate, TaskUpdate, TaskPublic
from sqlmodel import select, func
import logging
from datetime import datetime, timezone
from ..auth.jwt import get_current_user, verify_user_id_match
from fastapi import Request

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter()

@router.get("/tasks",
           response_model=List[TaskPublic],
           summary="List user tasks",
           description="Retrieve all tasks for a specific user.")
async def list_tasks(
    current_user: dict = Depends(get_current_user),
    session: AsyncSession = Depends(get_async_session)
):
    """
    Get all tasks for a specific user.

    Args:
        current_user: The authenticated user from JWT token
        session: Database session dependency

    Returns:
        List of TaskPublic objects representing the user's tasks
    """
    try:
        user_id = current_user["user_id"]

        statement = select(Task).where(Task.user_id == str(user_id))
        results = await session.execute(statement)
        tasks = results.scalars().all()
        logger.info(f"Retrieved {len(tasks)} tasks for user {user_id}")
        return tasks
    except HTTPException:
        # Re-raise HTTP exceptions (like 401)
        raise
    except Exception as e:
        logger.error(f"Error retrieving tasks for user {user_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error retrieving tasks"
        )

@router.post("/tasks",
            response_model=TaskPublic,
            status_code=status.HTTP_201_CREATED,
            summary="Create new task",
            description="Create a new task for a specific user.")
async def create_task(
    task: TaskCreate,
    current_user: dict = Depends(get_current_user),
    session: AsyncSession = Depends(get_async_session)
):
    """
    Create a new task for a specific user.

    Args:
        current_user: The authenticated user from JWT token
        task: Task creation data
        session: Database session dependency

    Returns:
        TaskPublic object representing the created task
    """
    try:
        user_id = current_user["user_id"]

        # Create the task with the authenticated user's ID
        db_task = Task(user_id=str(user_id), **task.model_dump())
        session.add(db_task)
        await session.commit()
        await session.refresh(db_task)
        logger.info(f"Created task {db_task.id} for user {user_id}")
        return db_task
    except HTTPException:
        # Re-raise HTTP exceptions (like 401)
        raise
    except Exception as e:
        logger.error(f"Error creating task for user {user_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error creating task"
        )

@router.get("/tasks/{task_id}",
           response_model=TaskPublic,
           summary="Get specific task",
           description="Retrieve a specific task for a specific user.")
async def get_task(
    task_id: str,
    current_user: dict = Depends(get_current_user),
    session: AsyncSession = Depends(get_async_session)
):
    """
    Get a specific task for a specific user.

    Args:
        task_id: The ID of the task to retrieve
        current_user: The authenticated user from JWT token
        session: Database session dependency

    Returns:
        TaskPublic object representing the requested task
    """
    try:
        user_id = current_user["user_id"]

        statement = select(Task).where(Task.id == task_id, Task.user_id == str(user_id))
        result = await session.execute(statement)
        db_task = result.scalar_one_or_none()

        if not db_task:
            logger.warning(f"Task {task_id} not found for user {user_id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )

        logger.info(f"Retrieved task {task_id} for user {user_id}")
        return db_task
    except HTTPException:
        # Re-raise HTTP exceptions (like 401)
        raise
    except Exception as e:
        logger.error(f"Error retrieving task {task_id} for user {user_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error retrieving task"
        )

@router.put("/tasks/{task_id}",
           response_model=TaskPublic,
           summary="Update specific task",
           description="Update a specific task for a specific user.")
async def update_task(
    task_id: str,
    task_update: TaskUpdate,
    current_user: dict = Depends(get_current_user),
    session: AsyncSession = Depends(get_async_session)
):
    """
    Update a specific task for a specific user.

    Args:
        task_id: The ID of the task to update
        task_update: Task update data
        current_user: The authenticated user from JWT token
        session: Database session dependency

    Returns:
        TaskPublic object representing the updated task
    """
    try:
        user_id = current_user["user_id"]

        statement = select(Task).where(Task.id == task_id, Task.user_id == str(user_id))
        result = await session.execute(statement)
        db_task = result.scalar_one_or_none()

        if not db_task:
            logger.warning(f"Task {task_id} not found for user {user_id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )

        # Update the task with the provided fields
        for field, value in task_update.model_dump(exclude_unset=True).items():
            setattr(db_task, field, value)

        db_task.updated_at = datetime.utcnow()
        await session.commit()
        await session.refresh(db_task)
        logger.info(f"Updated task {task_id} for user {user_id}")
        return db_task
    except HTTPException:
        # Re-raise HTTP exceptions (like 401)
        raise
    except Exception as e:
        logger.error(f"Error updating task {task_id} for user {user_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error updating task"
        )

@router.delete("/tasks/{task_id}",
              status_code=status.HTTP_204_NO_CONTENT,
              summary="Delete specific task",
              description="Delete a specific task for a specific user.")
async def delete_task(
    task_id: str,
    current_user: dict = Depends(get_current_user),
    session: AsyncSession = Depends(get_async_session)
):
    """
    Delete a specific task for a specific user.

    Args:
        task_id: The ID of the task to delete
        current_user: The authenticated user from JWT token
        session: Database session dependency
    """
    try:
        user_id = current_user["user_id"]

        statement = select(Task).where(Task.id == task_id, Task.user_id == str(user_id))
        result = await session.execute(statement)
        db_task = result.scalar_one_or_none()

        if not db_task:
            logger.warning(f"Task {task_id} not found for user {user_id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )

        await session.delete(db_task)
        await session.commit()
        logger.info(f"Deleted task {task_id} for user {user_id}")
        return
    except HTTPException:
        # Re-raise HTTP exceptions (like 401)
        raise
    except Exception as e:
        logger.error(f"Error deleting task {task_id} for user {user_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error deleting task"
        )

@router.patch("/tasks/{task_id}/complete",
             response_model=TaskPublic,
             summary="Toggle task completion",
             description="Toggle the completion status of a specific task for a specific user.")
async def toggle_task_completion(
    task_id: str,
    current_user: dict = Depends(get_current_user),
    session: AsyncSession = Depends(get_async_session)
):
    """
    Toggle the completion status of a specific task for a specific user.

    Args:
        task_id: The ID of the task to toggle
        current_user: The authenticated user from JWT token
        session: Database session dependency

    Returns:
        TaskPublic object representing the updated task
    """
    try:
        user_id = current_user["user_id"]

        statement = select(Task).where(Task.id == task_id, Task.user_id == str(user_id))
        result = await session.execute(statement)
        db_task = result.scalar_one_or_none()

        if not db_task:
            logger.warning(f"Task {task_id} not found for user {user_id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )

        # Toggle the completion status
        db_task.is_completed = not db_task.is_completed
        db_task.updated_at = datetime.utcnow()
        await session.commit()
        await session.refresh(db_task)
        logger.info(f"Toggled completion status for task {task_id} for user {user_id}, now: {db_task.is_completed}")
        return db_task
    except HTTPException:
        # Re-raise HTTP exceptions (like 401)
        raise
    except Exception as e:
        logger.error(f"Error toggling task completion {task_id} for user {user_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error updating task completion status"
        )