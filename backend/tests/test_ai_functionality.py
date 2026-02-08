import pytest
import asyncio
import os
from unittest.mock import AsyncMock, patch, MagicMock
from fastapi.testclient import TestClient
from sqlmodel import SQLModel, create_engine
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.pool import StaticPool

from src.main import app
from src.services.ai_client import GroqAIClient
from src.api.orchestrator import detect_intent, execute_tool_call
from src.models.conversation import Conversation, Message
from src.models.task import Task


@pytest.fixture
def client():
    """Create a test client for the API"""
    with TestClient(app) as c:
        yield c


@pytest.fixture
def mock_groq_client():
    """Mock the Groq AI client"""
    with patch('src.services.ai_client.GroqAIClient') as mock:
        mock_instance = MagicMock()
        mock_instance.chat_completion = AsyncMock(return_value={
            "choices": [{
                "message": {
                    "content": "Test response",
                    "tool_calls": []
                }
            }]
        })
        mock.return_value = mock_instance
        yield mock_instance


@pytest.mark.asyncio
async def test_groq_ai_client_initialization():
    """Test that the Groq AI client initializes properly with environment variables"""
    # Set the environment variable for testing
    os.environ["GROQ_API_KEY"] = "gsk_test_key"

    # Test successful initialization
    client = GroqAIClient()
    assert client.model == "llama-3.3-70b"

    # Test that it raises an error without the API key
    if "GROQ_API_KEY" in os.environ:
        del os.environ["GROQ_API_KEY"]

    with pytest.raises(ValueError, match="GROQ_API_KEY environment variable is required"):
        GroqAIClient()


@pytest.mark.asyncio
async def test_detect_intent_add_task():
    """Test intent detection for adding tasks"""
    message = "Add a task to buy groceries"
    intent, params = detect_intent(message)

    assert intent == "add_task"
    assert "title" in params
    assert params["title"] == "buy groceries"


@pytest.mark.asyncio
async def test_detect_intent_list_tasks():
    """Test intent detection for listing tasks"""
    message = "Show me my pending tasks"
    intent, params = detect_intent(message)

    assert intent == "list_tasks"
    assert params["status"] == "pending"


@pytest.mark.asyncio
async def test_detect_intent_complete_task():
    """Test intent detection for completing tasks"""
    message = "Complete the grocery task"
    intent, params = detect_intent(message)

    assert intent == "complete_task"
    assert "task_reference" in params
    assert params["task_reference"] == "grocery"


@pytest.mark.asyncio
async def test_detect_intent_delete_task():
    """Test intent detection for deleting tasks"""
    message = "Delete the meeting task"
    intent, params = detect_intent(message)

    assert intent == "delete_task"
    assert "task_reference" in params
    assert params["task_reference"] == "meeting"


@pytest.mark.asyncio
async def test_orchestrate_endpoint_exists(client):
    """Test that the orchestrate endpoint exists"""
    # This will likely fail without a valid user_id and proper authentication,
    # but we can at least verify the endpoint path exists
    response = client.post("/api/test_user/orchestrate", json={
        "message": "test",
        "user_id": "test_user"
    })

    # Expect either 401 (unauthorized) or 422 (validation error) rather than 404 (not found)
    assert response.status_code in [401, 403, 422, 400]


@pytest.mark.asyncio
async def test_chat_endpoint_exists(client):
    """Test that the chat endpoint exists"""
    response = client.post("/api/test_user/chat", json={
        "message": "test",
        "user_id": "test_user"
    })

    # Expect either 401 (unauthorized) or 422 (validation error) rather than 404 (not found)
    assert response.status_code in [401, 403, 422, 400]


@pytest.mark.asyncio
async def test_groq_connection_stability(mock_groq_client):
    """Test that the Groq client handles API calls properly"""
    os.environ["GROQ_API_KEY"] = "gsk_test_key"

    client = GroqAIClient()
    messages = [{"role": "user", "content": "Hello"}]

    # Test that the chat completion method is called properly
    response = await client.chat_completion(messages)

    # Verify the response structure
    assert "choices" in response
    assert len(response["choices"]) > 0
    assert "message" in response["choices"][0]