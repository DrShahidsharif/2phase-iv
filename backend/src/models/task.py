from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime, timezone
import uuid

class TaskBaseWithoutUserId(SQLModel):
    """
    Base model for Task with common fields, excluding user_id.
    """
    title: str = Field(
        min_length=1,
        max_length=255,
        description="Task title with minimum 1 and maximum 255 characters"
    )
    description: Optional[str] = Field(
        default=None,
        max_length=1000,
        description="Optional task description with maximum 1000 characters"
    )
    is_completed: bool = Field(
        default=False,
        description="Boolean indicating if the task is completed"
    )

class Task(TaskBaseWithoutUserId, table=True):
    """
    Task model representing a user's task in the database.
    """
    id: Optional[str] = Field(
        default_factory=lambda: str(uuid.uuid4()),
        primary_key=True,
        description="Unique identifier for the task"
    )
    user_id: str = Field(
        index=True,
        description="ID of the user who owns this task"
    )
    created_at: datetime = Field(
        default_factory=lambda: datetime.utcnow(),
        description="Timestamp when the task was created"
    )
    updated_at: datetime = Field(
        default_factory=lambda: datetime.utcnow(),
        description="Timestamp when the task was last updated"
    )

class TaskCreate(TaskBaseWithoutUserId):
    """
    Model for creating a new task - user_id is provided separately from URL.
    """
    pass

class TaskUpdate(SQLModel):
    """
    Model for updating an existing task.
    """
    title: Optional[str] = Field(default=None, min_length=1, max_length=255)
    description: Optional[str] = Field(default=None, max_length=1000)
    is_completed: Optional[bool] = Field(default=None)

class TaskPublic(TaskBaseWithoutUserId):
    """
    Public model for returning task data without internal fields.
    """
    id: str
    user_id: str
    created_at: datetime
    updated_at: datetime