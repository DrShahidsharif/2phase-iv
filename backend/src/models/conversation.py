from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime
import uuid
from enum import Enum
from sqlalchemy import JSON


class MessageType(str, Enum):
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"


class Conversation(SQLModel, table=True):
    """
    Conversation model representing a user's conversation with the AI chatbot.
    """
    id: Optional[str] = Field(
        default_factory=lambda: str(uuid.uuid4()),
        primary_key=True,
        description="Unique identifier for the conversation"
    )
    user_id: str = Field(
        index=True,
        description="ID of the user who owns this conversation"
    )
    title: str = Field(
        default="New Conversation",
        max_length=255,
        description="Title of the conversation"
    )
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Timestamp when the conversation was created"
    )
    updated_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Timestamp when the conversation was last updated"
    )


class Message(SQLModel, table=True):
    """
    Message model representing individual messages in a conversation.
    """
    id: Optional[str] = Field(
        default_factory=lambda: str(uuid.uuid4()),
        primary_key=True,
        description="Unique identifier for the message"
    )
    conversation_id: str = Field(
        foreign_key="conversation.id",
        index=True,
        description="ID of the conversation this message belongs to"
    )
    user_id: str = Field(
        index=True,
        description="ID of the user who sent this message"
    )
    role: MessageType = Field(
        description="Role of the message sender (user, assistant, system)"
    )
    content: str = Field(
        description="Content of the message"
    )
    timestamp: datetime = Field(
        default_factory=datetime.utcnow,
        description="Timestamp when the message was sent"
    )
    message_metadata: Optional[dict] = Field(
        default=None,
        sa_type=JSON,
        description="Additional metadata about the message"
    )