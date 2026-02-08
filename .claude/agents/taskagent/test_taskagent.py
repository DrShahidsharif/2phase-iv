"""
Tests for TaskAgent
"""

import pytest
import asyncio
from unittest.mock import AsyncMock, patch

from taskagent import TaskAgent


@pytest.fixture
def task_agent():
    """Create a TaskAgent instance for testing."""
    return TaskAgent()


@pytest.mark.asyncio
async def test_process_natural_language_add_task(task_agent):
    """Test processing natural language for adding tasks."""
    result = task_agent.process_natural_language("Add a task to buy groceries")

    assert result['tool'] == 'add_task'
    assert 'buy groceries' in result['params']['title'].lower()


@pytest.mark.asyncio
async def test_process_natural_language_list_tasks(task_agent):
    """Test processing natural language for listing tasks."""
    result = task_agent.process_natural_language("Show me my tasks")

    assert result['tool'] == 'list_tasks'


@pytest.mark.asyncio
async def test_process_natural_language_complete_task(task_agent):
    """Test processing natural language for completing tasks."""
    result = task_agent.process_natural_language("I finished the report")

    assert result['tool'] == 'complete_task'
    assert 'report' in result['params']['title'].lower()


@pytest.mark.asyncio
async def test_process_natural_language_delete_task(task_agent):
    """Test processing natural language for deleting tasks."""
    result = task_agent.process_natural_language("Delete the cancelled meeting")

    assert result['tool'] == 'delete_task'
    assert 'meeting' in result['params']['title'].lower()


@pytest.mark.asyncio
async def test_process_natural_language_update_task(task_agent):
    """Test processing natural language for updating tasks."""
    result = task_agent.process_natural_language("Update the deadline for the report to Monday")

    assert result['tool'] == 'update_task'
    assert 'report' in result['params']['title'].lower()


@pytest.mark.asyncio
async def test_add_task_method(task_agent):
    """Test the add_task method."""
    result = await task_agent.add_task("Test task", "Test description", "high")

    assert result['status'] == 'success'
    assert 'Test task' in result['message']
    assert result['task']['title'] == 'Test task'


@pytest.mark.asyncio
async def test_list_tasks_method(task_agent):
    """Test the list_tasks method."""
    result = await task_agent.list_tasks()

    assert result['status'] == 'success'
    assert 'tasks' in result


@pytest.mark.asyncio
async def test_complete_task_method(task_agent):
    """Test the complete_task method."""
    result = await task_agent.complete_task("Test task")

    assert result['status'] == 'success'
    assert 'Test task' in result['message']


@pytest.mark.asyncio
async def test_delete_task_method(task_agent):
    """Test the delete_task method."""
    result = await task_agent.delete_task("Test task")

    assert result['status'] == 'success'
    assert 'Test task' in result['message']


@pytest.mark.asyncio
async def test_update_task_method(task_agent):
    """Test the update_task method."""
    updates = {"priority": "high", "description": "Updated description"}
    result = await task_agent.update_task("Test task", updates)

    assert result['status'] == 'success'
    assert 'Test task' in result['message']


def test_identify_add_task_patterns(task_agent):
    """Test different patterns for identifying add task requests."""
    patterns = [
        "Add a task to buy groceries",
        "Create a task to finish report",
        "I need to schedule a meeting",
        "I have to clean the house"
    ]

    for pattern in patterns:
        result = task_agent._identify_add_task(pattern)
        assert result['tool'] == 'add_task'
        assert result['params']['title']


def test_identify_complete_task_patterns(task_agent):
    """Test different patterns for identifying complete task requests."""
    patterns = [
        "I finished the report",
        "I completed the assignment",
        "Done with grocery shopping",
        "Complete the meeting"
    ]

    for pattern in patterns:
        result = task_agent._identify_complete_task(pattern)
        assert result['tool'] == 'complete_task'


def test_identify_delete_task_patterns(task_agent):
    """Test different patterns for identifying delete task requests."""
    patterns = [
        "Delete the cancelled meeting",
        "Remove the old appointment",
        "Cancel the meeting",
        "Get rid of the old task"
    ]

    for pattern in patterns:
        result = task_agent._identify_delete_task(pattern)
        assert result['tool'] == 'delete_task'


def test_identify_update_task_patterns(task_agent):
    """Test different patterns for identifying update task requests."""
    patterns = [
        "Update the deadline for the report to Monday",
        "Change the meeting to tomorrow",
        "Update the report task with new details"
    ]

    for pattern in patterns:
        result = task_agent._identify_update_task(pattern)
        assert result['tool'] == 'update_task'


if __name__ == "__main__":
    # Run tests if executed directly
    pytest.main([__file__])