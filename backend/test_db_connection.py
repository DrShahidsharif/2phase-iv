#!/usr/bin/env python3
"""
Test script to verify database connection to Neon PostgreSQL
"""
import asyncio
import os
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy import text

# Load environment variables
load_dotenv()

# Get database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./test.db")

print(f"Testing database connection...")
print(f"DATABASE_URL: {DATABASE_URL}")

async def test_connection():
    try:
        # Create async engine
        engine = create_async_engine(DATABASE_URL.replace("postgresql://", "postgresql+asyncpg://").replace("postgres://", "postgresql+asyncpg://"))

        # Test the connection
        async with engine.connect() as conn:
            result = await conn.execute(text("SELECT version();"))
            version = result.scalar()
            print(f"✓ Successfully connected to database!")
            print(f"Database version: {version}")

        # Dispose of the engine
        await engine.dispose()
        return True

    except Exception as e:
        print(f"✗ Database connection failed: {str(e)}")
        return False

if __name__ == "__main__":
    success = asyncio.run(test_connection())
    if success:
        print("\nDatabase connection test passed!")
    else:
        print("\nDatabase connection test failed!")
        exit(1)