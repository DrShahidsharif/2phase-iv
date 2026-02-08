import pytest
import asyncio
from fastapi.testclient import TestClient
from src.database.connection import async_engine
from sqlmodel import SQLModel

# Initialize the database tables before running tests
async def create_tables():
    async with async_engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)

# Create test client - the app will be imported after environment is set in conftest.py
def test_read_root(client):
    """Test the root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert data["message"] == "Task Manager API"

def test_health_check(client):
    """Test the health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"

def test_create_and_get_task(client):
    """Test creating and getting a task"""
    user_id = "test_user_123"

    # Create a task
    task_data = {
        "title": "Test Task",
        "description": "This is a test task",
        "is_completed": False
    }

    response = client.post(f"/api/{user_id}/tasks", json=task_data)
    assert response.status_code == 201

    created_task = response.json()
    assert created_task["title"] == "Test Task"
    assert created_task["description"] == "This is a test task"
    assert created_task["user_id"] == user_id
    assert "id" in created_task

    task_id = created_task["id"]

    # Get the created task
    response = client.get(f"/api/{user_id}/tasks/{task_id}")
    assert response.status_code == 200

    retrieved_task = response.json()
    assert retrieved_task["id"] == task_id
    assert retrieved_task["title"] == "Test Task"

def test_list_tasks_for_user(client):
    """Test listing tasks for a user"""
    user_id = "test_user_456"

    # Create a task
    task_data = {
        "title": "List Test Task",
        "description": "This is a test for listing",
        "is_completed": False
    }

    response = client.post(f"/api/{user_id}/tasks", json=task_data)
    assert response.status_code == 201

    created_task = response.json()
    task_id = created_task["id"]
    assert created_task["user_id"] == user_id

    # List tasks for this user
    response = client.get(f"/api/{user_id}/tasks")
    assert response.status_code == 200

    tasks = response.json()
    assert len(tasks) >= 1
    # Find our specific task in the list
    found_task = next((t for t in tasks if t["id"] == task_id), None)
    assert found_task is not None
    assert found_task["title"] == "List Test Task"

def test_update_task(client):
    """Test updating a task"""
    user_id = "test_user_789"

    # Create a task
    task_data = {
        "title": "Original Title",
        "description": "Original Description",
        "is_completed": False
    }

    response = client.post(f"/api/{user_id}/tasks", json=task_data)
    assert response.status_code == 201

    created_task = response.json()
    task_id = created_task["id"]
    assert created_task["title"] == "Original Title"

    # Update the task
    update_data = {
        "title": "Updated Title",
        "description": "Updated Description",
        "is_completed": True
    }

    response = client.put(f"/api/{user_id}/tasks/{task_id}", json=update_data)
    assert response.status_code == 200

    updated_task = response.json()
    assert updated_task["id"] == task_id
    assert updated_task["title"] == "Updated Title"
    assert updated_task["is_completed"] is True

def test_toggle_task_completion(client):
    """Test toggling task completion status"""
    user_id = "test_user_999"

    # Create a task
    task_data = {
        "title": "Toggle Test Task",
        "description": "Task for testing completion toggle",
        "is_completed": False
    }

    response = client.post(f"/api/{user_id}/tasks", json=task_data)
    assert response.status_code == 201

    created_task = response.json()
    task_id = created_task["id"]
    assert created_task["is_completed"] is False

    # Toggle completion status
    response = client.patch(f"/api/{user_id}/tasks/{task_id}/complete")
    assert response.status_code == 200

    toggled_task = response.json()
    assert toggled_task["id"] == task_id
    assert toggled_task["is_completed"] is True  # Should now be True

    # Toggle again to make sure it goes back to False
    response = client.patch(f"/api/{user_id}/tasks/{task_id}/complete")
    assert response.status_code == 200

    toggled_back_task = response.json()
    assert toggled_back_task["id"] == task_id
    assert toggled_back_task["is_completed"] is False  # Should now be False

def test_delete_task(client):
    """Test deleting a task"""
    user_id = "test_user_000"

    # Create a task
    task_data = {
        "title": "Delete Test Task",
        "description": "Task for testing deletion",
        "is_completed": False
    }

    response = client.post(f"/api/{user_id}/tasks", json=task_data)
    assert response.status_code == 201

    created_task = response.json()
    task_id = created_task["id"]
    assert created_task["title"] == "Delete Test Task"

    # Verify task exists
    response = client.get(f"/api/{user_id}/tasks/{task_id}")
    assert response.status_code == 200

    # Delete the task
    response = client.delete(f"/api/{user_id}/tasks/{task_id}")
    assert response.status_code == 204  # No content

    # Verify task is gone
    response = client.get(f"/api/{user_id}/tasks/{task_id}")
    assert response.status_code == 404

def test_user_isolation(client):
    """Test that users can't access other users' tasks"""
    user1_id = "user1_test"
    user2_id = "user2_test"

    # Create a task for user1
    task_data = {
        "title": "User1's Private Task",
        "description": "This should not be accessible to user2",
        "is_completed": False
    }

    response = client.post(f"/api/{user1_id}/tasks", json=task_data)
    assert response.status_code == 201

    created_task = response.json()
    task_id = created_task["id"]
    assert created_task["user_id"] == user1_id

    # Try to access user1's task as user2 - should fail
    response = client.get(f"/api/{user2_id}/tasks/{task_id}")
    assert response.status_code == 404  # Task not found for user2

    # User2 should not see user1's task in their list
    response = client.get(f"/api/{user2_id}/tasks")
    assert response.status_code == 200
    user2_tasks = response.json()
    # Should not contain user1's task
    user1_task_in_user2_list = next((t for t in user2_tasks if t["id"] == task_id), None)
    assert user1_task_in_user2_list is None