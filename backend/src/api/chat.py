from fastapi import APIRouter, Depends, HTTPException, status
from typing import List, Optional
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select, func
from datetime import datetime
from ..database.connection import get_async_session
from ..models.conversation import Conversation, Message, MessageType
from ..models.user import User
from ..auth.jwt import get_current_user
from ..services.ai_client import GroqAIClient
from pydantic import BaseModel
import logging
import uuid

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter()


class ChatRequest(BaseModel):
    """
    Request model for chat endpoint.
    """
    conversation_id: Optional[str] = None
    message: str
    user_id: str


class ChatResponse(BaseModel):
    """
    Response model for chat endpoint.
    """
    conversation_id: str
    response: str
    timestamp: datetime


@router.post("/chat",
             response_model=ChatResponse,
             summary="Chat with AI assistant",
             description="Send a message to the AI assistant and get a response.")
async def chat(
    chat_request: ChatRequest,
    current_user: dict = Depends(get_current_user),
    session: AsyncSession = Depends(get_async_session)
):
    """
    Chat endpoint that processes user messages and returns AI responses.
    This endpoint follows the stateless flow where every request sends the conversation_id,
    the backend fetches history from Neon DB, runs the Orchestrator, calls MCP tools,
    and saves everything back before responding.

    Args:
        chat_request: The chat request containing conversation_id, message, and user_id
        current_user: The authenticated user from JWT token
        session: Database session dependency

    Returns:
        ChatResponse object containing the conversation_id and AI response
    """
    try:
        user_id = current_user["user_id"]

        # Verify that the user_id in the token matches the user_id in the request
        if user_id != chat_request.user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="User ID mismatch"
            )

        # Get or create conversation
        conversation_id = chat_request.conversation_id
        if conversation_id:
            # Check if conversation exists and belongs to user
            conversation_statement = select(Conversation).where(
                Conversation.id == conversation_id,
                Conversation.user_id == str(user_id)
            )
            conversation_result = await session.execute(conversation_statement)
            conversation = conversation_result.scalar_one_or_none()

            if not conversation:
                # If conversation doesn't exist or doesn't belong to user, create a new one
                conversation = Conversation(
                    id=str(uuid.uuid4()),
                    user_id=str(user_id),
                    title=f"Conversation {datetime.utcnow().strftime('%Y-%m-%d %H:%M')}"
                )
                session.add(conversation)
        else:
            # Create new conversation
            conversation = Conversation(
                id=str(uuid.uuid4()),
                user_id=str(user_id),
                title=f"Conversation {datetime.utcnow().strftime('%Y-%m-%d %H:%M')}"
            )
            session.add(conversation)

        await session.commit()
        await session.refresh(conversation)

        # Save user message to the database
        user_message = Message(
            conversation_id=conversation.id,
            user_id=str(user_id),
            role=MessageType.USER,
            content=chat_request.message,
            timestamp=datetime.utcnow()
        )
        session.add(user_message)
        await session.commit()
        await session.refresh(user_message)

        # Fetch conversation history from the database
        history_statement = select(Message).where(
            Message.conversation_id == conversation.id
        ).order_by(Message.timestamp.asc())

        history_result = await session.execute(history_statement)
        history_messages = history_result.scalars().all()

        # Prepare messages for the AI client
        messages = []

        # Add system message to guide the AI behavior
        messages.append({
            "role": "system",
            "content": "You are a helpful AI assistant for managing tasks. ALWAYS use the provided tools for adding, listing, completing, deleting, or updating tasks when the user requests task management actions. Use tools: add_task, list_tasks, complete_task, delete_task, update_task. Only respond to the user's current message, not previous messages unless specifically asked to refer to them. Be concise and helpful."
        })

        # Add historical messages to the conversation
        for msg in history_messages[:-1]:  # Exclude the current user message
            role = "user" if msg.role == MessageType.USER else "assistant"
            messages.append({
                "role": role,
                "content": msg.content
            })

        # Add the current user message
        messages.append({
            "role": "user",
            "content": chat_request.message
        })

        # Initialize the AI client and get response
        ai_client = GroqAIClient()
        response = await ai_client.chat_completion(messages)

        # Extract the AI response
        ai_response = response["choices"][0]["message"]["content"]

        # Save AI response to the database
        ai_message = Message(
            conversation_id=conversation.id,
            user_id=str(user_id),  # This represents the assistant's "user" ID in the context
            role=MessageType.ASSISTANT,
            content=ai_response,
            timestamp=datetime.utcnow()
        )
        session.add(ai_message)
        await session.commit()

        logger.info(f"Processed chat message for user {user_id} in conversation {conversation.id}")

        return ChatResponse(
            conversation_id=conversation.id,
            response=ai_response,
            timestamp=datetime.utcnow()
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"AI Error: {str(e)}")
        logger.error(f"Error processing chat for user {user_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error processing chat message"
        )


@router.get("/conversations",
             response_model=List[Conversation],
             summary="Get user's conversations",
             description="Retrieve all conversations for a specific user.")
async def get_user_conversations(
    current_user: dict = Depends(get_current_user),
    session: AsyncSession = Depends(get_async_session)
):
    """
    Get all conversations for a specific user.

    Args:
        current_user: The authenticated user from JWT token
        session: Database session dependency

    Returns:
        List of Conversation objects
    """
    try:
        user_id = current_user["user_id"]
        statement = select(Conversation).where(Conversation.user_id == str(user_id))
        results = await session.execute(statement)
        conversations = results.scalars().all()
        logger.info(f"Retrieved {len(conversations)} conversations for user {user_id}")
        return conversations
    except Exception as e:
        logger.error(f"Error retrieving conversations for user {user_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error retrieving conversations"
        )


@router.get("/conversations/{conversation_id}/messages",
             response_model=List[Message],
             summary="Get conversation messages",
             description="Retrieve all messages in a specific conversation.")
async def get_conversation_messages(
    conversation_id: str,
    current_user: dict = Depends(get_current_user),
    session: AsyncSession = Depends(get_async_session)
):
    """
    Get all messages in a specific conversation for a user.

    Args:
        conversation_id: The ID of the conversation
        current_user: The authenticated user from JWT token
        session: Database session dependency

    Returns:
        List of Message objects
    """
    try:
        user_id = current_user["user_id"]
        statement = select(Message).where(
            Message.conversation_id == conversation_id,
            Message.user_id == str(user_id)
        ).order_by(Message.timestamp.asc())
        results = await session.execute(statement)
        messages = results.scalars().all()

        logger.info(f"Retrieved {len(messages)} messages for user {user_id} in conversation {conversation_id}")
        return messages
    except Exception as e:
        logger.error(f"Error retrieving messages for user {user_id} in conversation {conversation_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error retrieving messages"
        )