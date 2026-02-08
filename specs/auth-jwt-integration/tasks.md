# Testable Tasks: Better Auth & JWT Integration

## Overview
Implement JWT-based authentication integration between Better Auth (frontend) and FastAPI (backend) to secure API endpoints with proper user data isolation.

## Phase 0: Environment Setup

### Task 0.1: Install Better Auth in Frontend
**Objective**: Install Better Auth with JWT plugin in the Next.js project
- [X] Install `better-auth` package in the frontend
- [X] Install the JWT plugin dependency
- [X] Verify installation completes without errors

**Test**:
```bash
cd frontend && npm install better-auth
```

### Task 0.2: Install JWT Library in Backend
**Objective**: Install python-jose for JWT validation in FastAPI
- [X] Install `python-jose[cryptography]` in the backend environment (added to requirements.txt)
- [X] Verify installation completes without errors

**Test**:
```bash
cd backend && pip install python-jose[cryptography]
```

### Task 0.3: Configure Environment Variables
**Objective**: Set up shared secret for JWT signing/verification
- [X] Add `BETTER_AUTH_SECRET` to frontend `.env.local`
- [X] Add `BETTER_AUTH_SECRET` to backend `.env`
- [X] Use the same secret value in both environments

**Test**:
```bash
# Verify environment variables are set
echo $BETTER_AUTH_SECRET
```

## Phase 1: Frontend Auth Configuration

### Task 1.1: Create Better Auth Configuration
**Objective**: Configure Better Auth with JWT plugin in frontend
- [X] Create `lib/auth/better-auth-config.js`
- [X] Configure JWT plugin with shared secret
- [X] Set appropriate token expiration time

**Test**:
```javascript
// Verify configuration file exists and has correct structure
// Check that JWT plugin is properly configured with secret
```

### Task 1.2: Initialize Better Auth Client
**Objective**: Set up Better Auth client in frontend application
- [X] Create auth client initialization
- [X] Configure client to work with JWT plugin
- [X] Ensure client can generate valid JWT tokens

**Test**:
```javascript
// Verify auth client can be initialized without errors
// Test that login generates a JWT token
```

## Phase 2: Backend Auth Implementation

### Task 2.1: Create JWT Utility Module
**Objective**: Implement JWT validation utilities in backend
- [X] Create `backend/src/auth/jwt.py`
- [X] Implement `verify_token` function to validate JWT signatures
- [X] Implement `get_current_user` FastAPI dependency
- [X] Include proper error handling with HTTP 401 for invalid tokens

**Test**:
```python
# Test with valid JWT token - should return user payload
# Test with invalid JWT token - should raise HTTPException with 401
# Test with expired JWT token - should raise HTTPException with 401
```

### Task 2.2: Implement User ID Validation
**Objective**: Add user ID matching validation in JWT utilities
- [X] Enhance `get_current_user` to extract user ID from token
- [X] Add validation to ensure token user ID matches URL parameter
- [X] Return HTTP 403 for user ID mismatches

**Test**:
```python
# Test with token user ID matching URL parameter - should succeed
# Test with token user ID not matching URL parameter - should return 403
```

### Task 2.3: Create Auth Middleware
**Objective**: Create authentication middleware for protected endpoints
- [X] Create `backend/src/auth/middleware.py`
- [X] Implement middleware to validate tokens on protected routes
- [X] Ensure middleware properly handles both valid and invalid tokens

**Test**:
```python
# Test middleware with valid token - should allow request
# Test middleware with invalid token - should return 401
```

## Phase 3: API Route Protection

### Task 3.1: Update GET /api/{user_id}/tasks
**Objective**: Add authentication to list tasks endpoint
- [X] Add `get_current_user` dependency to endpoint
- [X] Verify user ID in token matches URL parameter
- [X] Return appropriate error codes (401, 403)

**Test**:
```python
# Test without token - should return 401
# Test with valid token matching user_id - should return tasks
# Test with valid token not matching user_id - should return 403
```

### Task 3.2: Update POST /api/{user_id}/tasks
**Objective**: Add authentication to create task endpoint
- [X] Add `get_current_user` dependency to endpoint
- [X] Verify user ID in token matches URL parameter
- [X] Return appropriate error codes (401, 403)

**Test**:
```python
# Test without token - should return 401
# Test with valid token matching user_id - should create task
# Test with valid token not matching user_id - should return 403
```

### Task 3.3: Update GET /api/{user_id}/tasks/{id}
**Objective**: Add authentication to get specific task endpoint
- [X] Add `get_current_user` dependency to endpoint
- [X] Verify user ID in token matches URL parameter
- [X] Return appropriate error codes (401, 403)

**Test**:
```python
# Test without token - should return 401
# Test with valid token matching user_id - should return task
# Test with valid token not matching user_id - should return 403
```

### Task 3.4: Update PUT /api/{user_id}/tasks/{id}
**Objective**: Add authentication to update task endpoint
- [X] Add `get_current_user` dependency to endpoint
- [X] Verify user ID in token matches URL parameter
- [X] Return appropriate error codes (401, 403)

**Test**:
```python
# Test without token - should return 401
# Test with valid token matching user_id - should update task
# Test with valid token not matching user_id - should return 403
```

### Task 3.5: Update DELETE /api/{user_id}/tasks/{id}
**Objective**: Add authentication to delete task endpoint
- [X] Add `get_current_user` dependency to endpoint
- [X] Verify user ID in token matches URL parameter
- [X] Return appropriate error codes (401, 403)

**Test**:
```python
# Test without token - should return 401
# Test with valid token matching user_id - should delete task
# Test with valid token not matching user_id - should return 403
```

### Task 3.6: Update PATCH /api/{user_id}/tasks/{id}/complete
**Objective**: Add authentication to toggle task completion endpoint
- [X] Add `get_current_user` dependency to endpoint
- [X] Verify user ID in token matches URL parameter
- [X] Return appropriate error codes (401, 403)

**Test**:
```python
# Test without token - should return 401
# Test with valid token matching user_id - should toggle completion
# Test with valid token not matching user_id - should return 403
```

## Phase 4: Validation and Testing

### Task 4.1: Create JWT Validation Endpoint
**Objective**: Add endpoint to validate JWT tokens
- [X] Create `GET /auth/validate-token` endpoint
- [X] Return token validity and user information
- [X] Return appropriate error codes for invalid tokens

**Test**:
```python
# Test with valid token - should return validity info
# Test with invalid token - should return 401
```

### Task 4.2: Update API Documentation
**Objective**: Update API documentation to reflect authentication requirements
- [X] Update existing API documentation to include auth headers
- [X] Document new error responses (401, 403)
- [X] Include example requests with Authorization headers

**Test**:
```bash
# Verify API documentation reflects auth requirements
# Check that example requests include Authorization header
```

### Task 4.3: End-to-End Authentication Testing
**Objective**: Test complete authentication flow
- [X] Test user login generates valid JWT
- [X] Test JWT can be used to access protected endpoints
- [X] Test user data isolation (user A can't access user B's data)
- [X] Verify error handling for invalid/missing tokens

**Test**:
```python
# Test complete flow: login -> get token -> use token -> access data
# Test cross-user access is blocked
# Test expired token handling
```