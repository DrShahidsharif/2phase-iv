import os
import asyncio
import pytest
from fastapi.testclient import TestClient
from src.database.connection import async_engine
from sqlmodel import SQLModel

# Set TESTING environment variable BEFORE any imports that use it
os.environ["TESTING"] = "true"

# Force reimport of modules after setting environment variable
import sys

# Clear modules from cache to force reimport
modules_to_clear = [name for name in sys.modules if name.startswith('src')]
for module_name in modules_to_clear:
    if module_name in sys.modules:
        del sys.modules[module_name]

# Now import the app after clearing the cache
from src.main import app

# Define mock functions for testing
async def mock_get_current_user():
    """Mock function to return a test user for authentication"""
    return {"user_id": "test_user_123"}

def mock_verify_user_id_match(token_user_id: str, url_user_id: str):
    """Mock function to bypass user ID validation during testing"""
    return True

# Override the dependencies for testing
from src.api import tasks
app.dependency_overrides[tasks.get_current_user] = mock_get_current_user
app.dependency_overrides[tasks.verify_user_id_match] = mock_verify_user_id_match


@pytest.fixture(scope="session")
def setup_test_db():
    """Setup test database before running tests"""
    async def create_tables():
        async with async_engine.begin() as conn:
            await conn.run_sync(SQLModel.metadata.create_all)

    asyncio.run(create_tables())


@pytest.fixture
def client(setup_test_db):
    """Create a test client"""
    yield TestClient(app)