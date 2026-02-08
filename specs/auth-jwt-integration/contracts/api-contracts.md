# API Contract: JWT Authentication Integration

## Protected Endpoints (All existing task endpoints)

**Authentication Required**: All endpoints now require valid JWT token in Authorization header.

### Authorization Header Format
**Header**: `Authorization: Bearer <JWT_TOKEN>`
**Required**: Yes for all endpoints
**Validation**: Token must be valid, not expired, and have valid signature

### User ID Matching Validation
**Validation**: JWT `sub` claim must match `{user_id}` in URL path
**Response on Mismatch**:
- Status: 403 Forbidden
- Body: `{"detail": "Access denied: User ID mismatch"}`

## GET /api/{user_id}/tasks
**Operation**: List all tasks for a user (with authentication)
**Method**: GET
**Headers**:
- `Authorization: Bearer <valid_jwt_token>` (Required)
**Path Parameters**:
- `user_id` (string/UUID): The ID of the user whose tasks to retrieve
**Response**:
- 200: Array of Task objects (if JWT valid and user_id matches)
- 401: Unauthorized (if JWT invalid, expired, or missing)
- 403: Forbidden (if JWT valid but user_id doesn't match token's sub claim)

## POST /api/{user_id}/tasks
**Operation**: Create a new task for a user (with authentication)
**Method**: POST
**Headers**:
- `Authorization: Bearer <valid_jwt_token>` (Required)
**Path Parameters**:
- `user_id` (string/UUID): The ID of the user to create the task for
**Request Body**:
```json
{
  "title": "string",
  "description": "string"
}
```
**Response**:
- 201: Created Task object (if JWT valid and user_id matches)
- 401: Unauthorized (if JWT invalid, expired, or missing)
- 403: Forbidden (if JWT valid but user_id doesn't match token's sub claim)

## GET /api/{user_id}/tasks/{id}
**Operation**: Get a specific task for a user (with authentication)
**Method**: GET
**Headers**:
- `Authorization: Bearer <valid_jwt_token>` (Required)
**Path Parameters**:
- `user_id` (string/UUID): The ID of the user
- `id` (string/UUID): The ID of the task to retrieve
**Response**:
- 200: Task object (if JWT valid and user_id matches)
- 401: Unauthorized (if JWT invalid, expired, or missing)
- 403: Forbidden (if JWT valid but user_id doesn't match token's sub claim)

## PUT /api/{user_id}/tasks/{id}
**Operation**: Update a specific task for a user (with authentication)
**Method**: PUT
**Headers**:
- `Authorization: Bearer <valid_jwt_token>` (Required)
**Path Parameters**:
- `user_id` (string/UUID): The ID of the user
- `id` (string/UUID): The ID of the task to update
**Request Body**:
```json
{
  "title": "string",
  "description": "string",
  "is_completed": false
}
```
**Response**:
- 200: Updated Task object (if JWT valid and user_id matches)
- 401: Unauthorized (if JWT invalid, expired, or missing)
- 403: Forbidden (if JWT valid but user_id doesn't match token's sub claim)

## DELETE /api/{user_id}/tasks/{id}
**Operation**: Delete a specific task for a user (with authentication)
**Method**: DELETE
**Headers**:
- `Authorization: Bearer <valid_jwt_token>` (Required)
**Path Parameters**:
- `user_id` (string/UUID): The ID of the user
- `id` (string/UUID): The ID of the task to delete
**Response**:
- 204: No Content (successfully deleted if JWT valid and user_id matches)
- 401: Unauthorized (if JWT invalid, expired, or missing)
- 403: Forbidden (if JWT valid but user_id doesn't match token's sub claim)

## PATCH /api/{user_id}/tasks/{id}/complete
**Operation**: Toggle completion status of a specific task for a user (with authentication)
**Method**: PATCH
**Headers**:
- `Authorization: Bearer <valid_jwt_token>` (Required)
**Path Parameters**:
- `user_id` (string/UUID): The ID of the user
- `id` (string/UUID): The ID of the task to toggle
**Response**:
- 200: Updated Task object (if JWT valid and user_id matches)
- 401: Unauthorized (if JWT invalid, expired, or missing)
- 403: Forbidden (if JWT valid but user_id doesn't match token's sub claim)

## JWT Validation Endpoints (New)

### GET /auth/validate-token
**Operation**: Validate a JWT token without accessing user data
**Method**: GET
**Headers**:
- `Authorization: Bearer <valid_jwt_token>` (Required)
**Response**:
- 200: `{"valid": true, "user_id": "string", "expires_at": "timestamp"}`
- 401: Unauthorized (if JWT invalid, expired, or missing)