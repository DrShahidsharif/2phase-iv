# Database Management & Optimization Skills

This document defines the reusable skills for managing Neon Serverless PostgreSQL using SQLModel ORM, focusing on performance, scalability, and data integrity as per Phase II requirements.

## Skill 1: Automated Schema Migration
- **Goal**: Synchronize SQLModel definitions with the Neon PostgreSQL physical schema.
- **Protocol**:
    1. Scan `backend/models.py` for changes in SQLModel classes.
    2. Use Alembic or SQLModel's `create_db_and_tables` utility for schema synchronization.
    3. Ensure `user_id` is always defined as a Foreign Key linked to the Auth provider's user table.
- **Implementation Target**: `backend/core/db.py`

## Skill 2: Efficient Query & Indexing (Performance)
- **Goal**: Minimize query latency and prevent full table scans.
- **Protocol**:
    1. Implement Composite Indexes on `(user_id, created_at)` for fast task sorting.
    2. Use `selectinload` or `joinedload` patterns to prevent N+1 query problems when fetching related data.
    3. Analyze slow queries using `EXPLAIN ANALYZE` and suggest index improvements.
- **Optimization Focus**: Ensuring sub-100ms response times for the Task Dashboard.

## Skill 3: Connection Pooling & Serverless Optimization
- **Goal**: Manage database connections efficiently in a serverless environment.
- **Protocol**:
    1. Configure the engine to handle Neon's connection limits.
    2. Use asynchronous sessions (`AsyncSession`) to prevent blocking the FastAPI event loop.
    3. Implement a "Ping" mechanism to verify connection health before executing transactions.

## Skill 4: Data Validation & Constraints
- **Goal**: Ensure data quality at the database level.
- **Protocol**:
    1. Enforce `NOT NULL` constraints on critical fields like `title` and `user_id`.
    2. Implement Pydantic-based validation before data reaches the SQLModel engine.
    3. Handle `IntegrityError` gracefully, returning clear `400 Bad Request` messages to the frontend.

## Skill 5: Backup & Rollback Recovery
- **Goal**: Protect data against accidental corruption or failed updates.
- **Protocol**:
    1. Wrap all write operations (POST, PUT, DELETE) in atomic transactions.
    2. Ensure an automatic `session.rollback()` occurs if any part of a multi-step operation fails.