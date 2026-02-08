# Auth Agent Skills & Security Protocols

This document defines the reusable skills and validation protocols for handling authentication in the Phase II Monorepo (Next.js + FastAPI + Better Auth).

## Skill 1: JWT Token Interceptor (Frontend)
- **Goal**: Automatically attach JWT tokens to every outgoing API request.
- **Protocol**:
    1. Retrieve the session token from Better Auth client.
    2. Inject it into the `Authorization` header using the format: `Bearer <token>`.
    3. Handle 401 (Unauthorized) responses by redirecting the user to the `/login` page.
- **Implementation Target**: `frontend/lib/api-client.ts`

## Skill 2: JWT Verification Middleware (Backend)
- **Goal**: Verify the authenticity of requests coming from the frontend.
- **Protocol**:
    1. Extract the token from the `Authorization` header.
    2. Use `BETTER_AUTH_SECRET` to verify the JWT signature.
    3. Decode the payload to extract `user_id` and `email`.
    4. Raise an `HTTP 401 Exception` if the token is invalid or expired.
- **Implementation Target**: `backend/middleware/auth.py`

## Skill 3: User Data Isolation (Multi-Tenancy)
- **Goal**: Ensure no user can access data belonging to another user.
- **Protocol**:
    1. Pass the extracted `user_id` from the middleware to every SQLModel query.
    2. Enforce a `WHERE task.user_id == current_user_id` clause on all CRUD operations (GET, POST, PUT, DELETE).
    3. Validate that ownership is checked before any update or deletion.
- **Implementation Target**: `backend/routes/tasks.py`

## Skill 4: Shared Secret Sync
- **Goal**: Maintain a single source of truth for the authentication secret.
- **Protocol**:
    1. Ensure both `.env` files (Frontend and Backend) contain the same `BETTER_AUTH_SECRET`.
    2. Never hardcode the secret; always fetch it from environment variables.