from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime, timezone
import uuid
import bcrypt

class UserBase(SQLModel):
    """
    Base model for User with common fields.
    """
    email: str = Field(
        unique=True,
        nullable=False,
        description="Unique email address for the user"
    )
    name: Optional[str] = Field(
        default=None,
        description="Optional display name for the user"
    )

class User(UserBase, table=True):
    """
    User model representing a registered user in the database.
    """
    id: Optional[str] = Field(
        default_factory=lambda: str(uuid.uuid4()),
        primary_key=True,
        description="Unique identifier for the user"
    )
    hashed_password: str = Field(
        nullable=False,
        description="Hashed password for the user"
    )
    created_at: datetime = Field(
        default_factory=lambda: datetime.utcnow(),
        description="Timestamp when the user account was created"
    )

    @classmethod
    def hash_password(cls, password: str) -> str:
        """Hash a password using bcrypt."""
        return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

    def verify_password(self, password: str) -> bool:
        """Verify a password against the stored hash."""
        return bcrypt.checkpw(password.encode('utf-8'), self.hashed_password.encode('utf-8'))

class UserCreate(UserBase):
    """
    Model for creating a new user.
    """
    password: str = Field(min_length=8, description="User password (minimum 8 characters)")

class UserLogin(SQLModel):
    """
    Model for user login.
    """
    email: str = Field(description="User email address")
    password: str = Field(description="User password")

class UserUpdate(SQLModel):
    """
    Model for updating an existing user.
    """
    email: Optional[str] = Field(default=None)
    name: Optional[str] = Field(default=None)

class UserPublic(UserBase):
    """
    Public model for returning user data without sensitive information.
    """
    id: str
    created_at: datetime