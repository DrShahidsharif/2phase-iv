"""
Tests for Orchestrator Agent
"""

import asyncio
import os
from unittest.mock import AsyncMock, patch
import pytest

from orchestrator import OrchestratorAgent


@pytest.fixture
def mock_env_vars():
    """Mock environment variables for testing."""
    os.environ["NEON_DB_URL"] = "postgresql://test:test@test:5432/testdb"
    os.environ["TASK_AGENT_ENDPOINT"] = "http://localhost:8000/task"


@pytest.mark.asyncio
async def test_orchestrator_initialization(mock_env_vars):
    """Test successful initialization of OrchestratorAgent."""
    orchestrator = OrchestratorAgent()

    assert orchestrator.db_url == "postgresql://test:test@test:5432/testdb"
    assert orchestrator.task_agent_endpoint == "http://localhost:8000/task"


@pytest.mark.asyncio
async def test_orchestrator_missing_env_vars():
    """Test that OrchestratorAgent raises error with missing env vars."""
    if "NEON_DB_URL" in os.environ:
        del os.environ["NEON_DB_URL"]

    with pytest.raises(ValueError, match="NEON_DB_URL environment variable is required"):
        OrchestratorAgent()


@pytest.mark.asyncio
async def test_fetch_conversation_history(mock_env_vars):
    """Test fetching conversation history."""
    orchestrator = OrchestratorAgent()

    # Mock the database connection and cursor
    mock_conn = AsyncMock()
    mock_cursor = AsyncMock()

    mock_conn.cursor.return_value.__aenter__.return_value = mock_cursor
    mock_cursor.fetchall.return_value = [
        {"id": 1, "conversation_id": "test_conv", "message": "Hello", "role": "user", "timestamp": "2023-01-01T00:00:00Z", "metadata": {}},
        {"id": 2, "conversation_id": "test_conv", "message": "Hi there", "role": "assistant", "timestamp": "2023-01-01T00:01:00Z", "metadata": {}}
    ]

    with patch.object(orchestrator, 'connect_to_db', return_value=mock_conn):
        result = await orchestrator.fetch_conversation_history("test_conv")

        # Verify the query was called with correct parameters
        mock_cursor.execute.assert_called_once()
        args, kwargs = mock_cursor.execute.call_args
        assert "conversation_id = %s" in args[0]

        # Verify the result is in chronological order (oldest first)
        assert len(result) == 2
        assert result[0]["message"] == "Hello"  # Oldest message first


@pytest.mark.asyncio
async def test_route_task_to_agent(mock_env_vars):
    """Test routing task to agent."""
    orchestrator = OrchestratorAgent()

    task = {"type": "test_task", "params": {"value": 42}}
    context = [{"message": "previous context"}]

    result = await orchestrator.route_task_to_agent(task, context)

    assert result["status"] == "success"
    assert result["message"] == "Task routed to TaskAgent"
    assert "task_id" in result
    assert "timestamp" in result


@pytest.mark.asyncio
async def test_process_request(mock_env_vars):
    """Test the full process_request flow."""
    orchestrator = OrchestratorAgent()

    # Mock the fetch_conversation_history method
    with patch.object(orchestrator, 'fetch_conversation_history',
                      return_value=[{"message": "test context"}]) as mock_fetch:
        # Mock the route_task_to_agent method
        with patch.object(orchestrator, 'route_task_to_agent',
                          return_value={"result": "success"}) as mock_route:

            task = {"type": "test", "params": {}}
            result = await orchestrator.process_request("test_conv", task)

            # Verify both methods were called
            mock_fetch.assert_called_once_with("test_conv")
            mock_route.assert_called_once_with(task, [{"message": "test context"}])

            # Verify the result structure
            assert result["conversation_id"] == "test_conv"
            assert result["conversation_history"] == [{"message": "test context"}]
            assert result["task_result"] == {"result": "success"}
            assert "timestamp" in result


if __name__ == "__main__":
    # Run tests if executed directly
    pytest.main([__file__])