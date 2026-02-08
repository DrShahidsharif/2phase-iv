# API Contract: Task Management Endpoints

## GET /api/{user_id}/tasks
**Operation**: List all tasks for a user
**Method**: GET
**Path Parameters**:
- `user_id` (string/UUID): The ID of the user whose tasks to retrieve
**Query Parameters**: None
**Request Body**: None
**Response**:
- 200: Array of Task objects
- 403: Forbidden if user_id doesn't match authenticated user
- 404: User not found

**Response Schema**:
```json
[
  {
    "id": "string",
    "user_id": "string",
    "title": "string",
    "description": "string",
    "is_completed": false,
    "created_at": "2023-01-01T00:00:00Z",
    "updated_at": "2023-01-01T00:00:00Z"
  }
]
```

## POST /api/{user_id}/tasks
**Operation**: Create a new task for a user
**Method**: POST
**Path Parameters**:
- `user_id` (string/UUID): The ID of the user to create the task for
**Query Parameters**: None
**Request Body**:
```json
{
  "title": "string",
  "description": "string"
}
```
**Response**:
- 201: Created Task object
- 400: Bad Request if required fields missing
- 403: Forbidden if user_id doesn't match authenticated user

**Response Schema**:
```json
{
  "id": "string",
  "user_id": "string",
  "title": "string",
  "description": "string",
  "is_completed": false,
  "created_at": "2023-01-01T00:00:00Z",
  "updated_at": "2023-01-01T00:00:00Z"
}
```

## GET /api/{user_id}/tasks/{id}
**Operation**: Get a specific task for a user
**Method**: GET
**Path Parameters**:
- `user_id` (string/UUID): The ID of the user
- `id` (string/UUID): The ID of the task to retrieve
**Query Parameters**: None
**Request Body**: None
**Response**:
- 200: Task object
- 403: Forbidden if user_id doesn't match authenticated user or task doesn't belong to user
- 404: Task not found

**Response Schema**:
```json
{
  "id": "string",
  "user_id": "string",
  "title": "string",
  "description": "string",
  "is_completed": false,
  "created_at": "2023-01-01T00:00:00Z",
  "updated_at": "2023-01-01T00:00:00Z"
}
```

## PUT /api/{user_id}/tasks/{id}
**Operation**: Update a specific task for a user
**Method**: PUT
**Path Parameters**:
- `user_id` (string/UUID): The ID of the user
- `id` (string/UUID): The ID of the task to update
**Query Parameters**: None
**Request Body**:
```json
{
  "title": "string",
  "description": "string",
  "is_completed": false
}
```
**Response**:
- 200: Updated Task object
- 400: Bad Request if required fields missing
- 403: Forbidden if user_id doesn't match authenticated user or task doesn't belong to user
- 404: Task not found

**Response Schema**:
```json
{
  "id": "string",
  "user_id": "string",
  "title": "string",
  "description": "string",
  "is_completed": false,
  "created_at": "2023-01-01T00:00:00Z",
  "updated_at": "2023-01-01T00:00:00Z"
}
```

## DELETE /api/{user_id}/tasks/{id}
**Operation**: Delete a specific task for a user
**Method**: DELETE
**Path Parameters**:
- `user_id` (string/UUID): The ID of the user
- `id` (string/UUID): The ID of the task to delete
**Query Parameters**: None
**Request Body**: None
**Response**:
- 204: No Content (successfully deleted)
- 403: Forbidden if user_id doesn't match authenticated user or task doesn't belong to user
- 404: Task not found

## PATCH /api/{user_id}/tasks/{id}/complete
**Operation**: Toggle completion status of a specific task for a user
**Method**: PATCH
**Path Parameters**:
- `user_id` (string/UUID): The ID of the user
- `id` (string/UUID): The ID of the task to toggle
**Query Parameters**: None
**Request Body**: None
**Response**:
- 200: Updated Task object with toggled completion status
- 403: Forbidden if user_id doesn't match authenticated user or task doesn't belong to user
- 404: Task not found

**Response Schema**:
```json
{
  "id": "string",
  "user_id": "string",
  "title": "string",
  "description": "string",
  "is_completed": true,
  "created_at": "2023-01-01T00:00:00Z",
  "updated_at": "2023-01-01T00:00:00Z"
}
```