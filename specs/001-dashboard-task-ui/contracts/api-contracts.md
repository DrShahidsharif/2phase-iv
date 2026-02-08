# API Contract: Dashboard Task Management UI

## GET /api/{user_id}/tasks
**Operation**: Fetch all tasks for a user (for dashboard display)
**Method**: GET
**Headers**:
- `Authorization: Bearer <valid_jwt_token>` (Required)
**Path Parameters**:
- `user_id` (string): The ID of the user whose tasks to retrieve
**Response**:
- 200: Array of Task objects (if JWT valid and user_id matches)
- 401: Unauthorized (if JWT invalid, expired, or missing)
- 403: Forbidden (if JWT valid but user_id doesn't match token's sub claim)

## POST /api/{user_id}/tasks
**Operation**: Create a new task (from dashboard quick add form)
**Method**: POST
**Headers**:
- `Authorization: Bearer <valid_jwt_token>` (Required)
**Path Parameters**:
- `user_id` (string): The ID of the user to create the task for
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
**Operation**: Get a specific task (for detailed view if implemented)
**Method**: GET
**Headers**:
- `Authorization: Bearer <valid_jwt_token>` (Required)
**Path Parameters**:
- `user_id` (string): The ID of the user
- `id` (string): The ID of the task to retrieve
**Response**:
- 200: Task object (if JWT valid and user_id matches)
- 401: Unauthorized (if JWT invalid, expired, or missing)
- 403: Forbidden (if JWT valid but user_id doesn't match token's sub claim)
- 404: Not Found (if task doesn't exist)

## PUT /api/{user_id}/tasks/{id}
**Operation**: Update a specific task (for editing if implemented)
**Method**: PUT
**Headers**:
- `Authorization: Bearer <valid_jwt_token>` (Required)
**Path Parameters**:
- `user_id` (string): The ID of the user
- `id` (string): The ID of the task to update
**Request Body**:
```json
{
  "title": "string",
  "description": "string",
  "is_completed": boolean
}
```
**Response**:
- 200: Updated Task object (if JWT valid and user_id matches)
- 401: Unauthorized (if JWT invalid, expired, or missing)
- 403: Forbidden (if JWT valid but user_id doesn't match token's sub claim)
- 404: Not Found (if task doesn't exist)

## DELETE /api/{user_id}/tasks/{id}
**Operation**: Delete a specific task (for dashboard task deletion)
**Method**: DELETE
**Headers**:
- `Authorization: Bearer <valid_jwt_token>` (Required)
**Path Parameters**:
- `user_id` (string): The ID of the user
- `id` (string): The ID of the task to delete
**Response**:
- 204: No Content (successfully deleted if JWT valid and user_id matches)
- 401: Unauthorized (if JWT invalid, expired, or missing)
- 403: Forbidden (if JWT valid but user_id doesn't match token's sub claim)
- 404: Not Found (if task doesn't exist)

## PATCH /api/{user_id}/tasks/{id}/complete
**Operation**: Toggle completion status of a specific task (for dashboard checkbox toggle)
**Method**: PATCH
**Headers**:
- `Authorization: Bearer <valid_jwt_token>` (Required)
**Path Parameters**:
- `user_id` (string): The ID of the user
- `id` (string): The ID of the task to toggle
**Response**:
- 200: Updated Task object (if JWT valid and user_id matches)
- 401: Unauthorized (if JWT invalid, expired, or missing)
- 403: Forbidden (if JWT valid but user_id doesn't match token's sub claim)
- 404: Not Found (if task doesn't exist)

## GET /auth/validate-token
**Operation**: Validate a JWT token without accessing user data
**Method**: GET
**Headers**:
- `Authorization: Bearer <valid_jwt_token>` (Required)
**Response**:
- 200: `{ "valid": true, "user_id": "string", "expires_at": "timestamp" }`
- 401: Unauthorized (if JWT invalid, expired, or missing)