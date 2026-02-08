# Master Backend Engineering Skills (Phase II)

This document defines the core competencies and automated workflows for the Backend Agent to ensure a scalable, secure, and high-performance FastAPI server.

## Skill 1: RESTful API Architecture & Routing
- **Goal**: Build a standardized, versioned, and documented API.
- **Protocol**:
    1. Organize routes using `APIRouter` in the `/backend/routes/` directory.
    2. Implement all 5 Basic Level endpoints (List, Create, Detail, Update, Delete, Toggle Complete).
    3. Use Pydantic models for request body validation and response serialization.
    4. Auto-generate OpenAPI documentation accessible via `/docs`.

## Skill 2: SQLModel & Neon DB Management
- **Goal**: Maintain a healthy, performant relational database.
- **Protocol**:
    1. Define shared models in `models.py` that function as both SQL tables and Pydantic schemas.
    2. Manage asynchronous database sessions using `sessionmaker` and `create_async_engine`.
    3. **Performance**: Implement "Skill 2" from database-skills.md (Indexing & N+1 prevention).
    4. Ensure the `DATABASE_URL` is parsed correctly for Neon's serverless connection string.

## Skill 3: Stateless JWT Authentication (The PDF Challenge)
- **Goal**: Secure the API using the shared `BETTER_AUTH_SECRET`.
- **Protocol**:
    1. Create a `get_current_user` dependency to extract and verify the JWT from the `Authorization: Bearer <token>` header.
    2. Validate the token signature and expiration.
    3. Raise `HTTP 401 Unauthorized` for any request missing a valid token.
    4. Ensure this middleware is applied globally or to all `/api/` protected routes.

## Skill 4: Strict Data Multi-Tenancy (User Isolation)
- **Goal**: Guarantee that users can never access each other's data.
- **Protocol**:
    1. Every database query MUST include a filter: `.where(Task.user_id == authenticated_user_id)`.
    2. For `PUT` and `DELETE` operations, verify ownership of the specific record before proceeding.
    3. Return `404 Not Found` if a user attempts to access an ID that exists in the DB but does not belong to them.

## Skill 5: Error Handling & Logging
- **Goal**: Provide a resilient backend with clear error messaging.
- **Protocol**:
    1. Use global exception handlers for `404`, `400`, and `500` errors.
    2. Return descriptive JSON error messages to help the Frontend Agent debug (e.g., `{"detail": "Task title is too long"}`).
    3. Log critical database errors to the console for real-time monitoring.