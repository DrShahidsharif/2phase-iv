# Todo Full-Stack Web Application - Authentication

This project implements JWT-based authentication between Better Auth (frontend) and FastAPI (backend) to secure API endpoints with proper user data isolation.

## Architecture

### Frontend (Next.js)
- Uses Better Auth with JWT plugin for user authentication
- Stores JWT tokens in browser storage
- Intercepts API calls to add Authorization headers automatically
- Uses shared `BETTER_AUTH_SECRET` for JWT generation

### Backend (FastAPI)
- Validates JWT tokens using python-jose library
- Uses shared `BETTER_AUTH_SECRET` for JWT verification
- Implements FastAPI Security dependencies for authentication
- Enforces user data isolation by matching JWT `sub` claim with URL user_id

## Setup

### Backend Setup
1. Install dependencies:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. Set up environment variables in `.env`:
   ```env
   BETTER_AUTH_SECRET=your-super-secret-key-here-replace-with-secure-value
   DATABASE_URL=sqlite:///./test.db  # or your PostgreSQL URL
   ```

3. The backend includes the following authentication components:
   - `src/auth/jwt.py` - JWT validation utilities
   - Authentication applied to all task endpoints
   - `/auth/validate-token` endpoint for token validation

### Frontend Setup
1. Install dependencies:
   ```bash
   cd frontend
   npm install better-auth
   ```

2. Set up environment variables in `.env.local`:
   ```env
   NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
   BETTER_AUTH_SECRET=your-super-secret-key-here-replace-with-secure-value
   ```

3. The frontend includes:
   - Better Auth configuration with JWT plugin
   - Auth client for login/logout functionality
   - JWT interceptor for API calls
   - API client with authentication

## API Endpoints with Authentication

All existing task endpoints now require JWT authentication:

- `GET /api/{user_id}/tasks` - List user tasks
- `POST /api/{user_id}/tasks` - Create new task
- `GET /api/{user_id}/tasks/{id}` - Get specific task
- `PUT /api/{user_id}/tasks/{id}` - Update task
- `DELETE /api/{user_id}/tasks/{id}` - Delete task
- `PATCH /api/{user_id}/tasks/{id}/complete` - Toggle task completion

New authentication endpoint:
- `GET /auth/validate-token` - Validate JWT token

## Security Features

1. **JWT Token Validation**: All API requests must include a valid JWT token in the Authorization header (`Authorization: Bearer <token>`)

2. **User ID Verification**: The JWT `sub` (subject) claim is verified against the `{user_id}` in the URL path to ensure users can only access their own data

3. **Proper Error Handling**:
   - 401 Unauthorized for invalid/missing tokens
   - 403 Forbidden for user ID mismatches
   - 404 Not Found for non-existent resources

4. **Data Isolation**: Users can only access tasks associated with their user_id

## Testing

The backend tests run with authentication bypass enabled by setting the `TESTING=true` environment variable, which allows the tests to function properly while maintaining the authentication implementation for production use.