from sqlmodel import create_engine, Session
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv
from typing import AsyncGenerator

# Load environment variables
load_dotenv()

# Get database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./test.db")

# For async operations - handle different async driver names
async_db_url = DATABASE_URL
if "postgresql" in async_db_url and "+asyncpg" not in async_db_url:
    # Convert to async driver if using PostgreSQL
    # For Neon/asyncpg, we need to handle SSL differently - remove incompatible parameters
    clean_url = DATABASE_URL
    if "?sslmode=require" in DATABASE_URL:
        clean_url = DATABASE_URL.replace("?sslmode=require", "")
    elif "&sslmode=require" in DATABASE_URL:
        clean_url = DATABASE_URL.replace("&sslmode=require", "")

    async_db_url = clean_url.replace("postgresql://", "postgresql+asyncpg://").replace("postgres://", "postgresql+asyncpg://")
elif "sqlite" in async_db_url and "+aiosqlite" not in async_db_url:
    # Convert to async driver if using SQLite
    async_db_url = DATABASE_URL.replace("sqlite:///", "sqlite+aiosqlite:///")

async_engine = create_async_engine(
    async_db_url,
    pool_pre_ping=True,
    connect_args={
        "server_settings": {
            "application_name": "TodoApp",
        }
    } if "postgresql" in async_db_url else {}
)

# Async session maker
AsyncSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=async_engine,
    class_=AsyncSession
)

# For sync operations - use the original URL but remove async driver names
sync_db_url = DATABASE_URL.replace("+asyncpg", "").replace("+aiosqlite", "")
sync_engine = create_engine(sync_db_url, pool_pre_ping=True)

async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    """Dependency to get async database session"""
    async with AsyncSessionLocal() as session:
        yield session