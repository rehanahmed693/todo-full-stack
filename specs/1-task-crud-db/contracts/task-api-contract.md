# API Contract: Task Management

## Base URL
`/api/{user_id}/tasks`

## Endpoints

### GET /api/{user_id}/tasks
**Description**: Retrieve all tasks for a specific user

**Parameters**:
- user_id (path): UUID of the user whose tasks to retrieve
- completed (query, optional): Filter by completion status (true/false)
- limit (query, optional): Maximum number of tasks to return (default: 50)
- offset (query, optional): Number of tasks to skip (default: 0)

**Headers**:
- Content-Type: application/json

**Request Body**: None

**Response**:
- 200: Success
  ```json
  {
    "tasks": [
      {
        "id": "uuid-string",
        "title": "Task title",
        "description": "Task description or null",
        "completed": false,
        "user_id": "uuid-string",
        "created_at": "2023-01-01T00:00:00Z",
        "updated_at": "2023-01-01T00:00:00Z"
      }
    ],
    "total": 10
  }
  ```
- 404: User not found
- 500: Internal server error

---

### POST /api/{user_id}/tasks
**Description**: Create a new task for a specific user

**Parameters**:
- user_id (path): UUID of the user creating the task

**Headers**:
- Content-Type: application/json

**Request Body**:
```json
{
  "title": "Task title",
  "description": "Task description or null"
}
```

**Response**:
- 201: Created
  ```json
  {
    "id": "uuid-string",
    "title": "Task title",
    "description": "Task description or null",
    "completed": false,
    "user_id": "uuid-string",
    "created_at": "2023-01-01T00:00:00Z",
    "updated_at": "2023-01-01T00:00:00Z"
  }
  ```
- 400: Invalid input data
- 404: User not found
- 422: Validation error
- 500: Internal server error

---

### GET /api/{user_id}/tasks/{id}
**Description**: Retrieve a specific task by ID for a user

**Parameters**:
- user_id (path): UUID of the user
- id (path): UUID of the task to retrieve

**Headers**:
- Content-Type: application/json

**Request Body**: None

**Response**:
- 200: Success
  ```json
  {
    "id": "uuid-string",
    "title": "Task title",
    "description": "Task description or null",
    "completed": false,
    "user_id": "uuid-string",
    "created_at": "2023-01-01T00:00:00Z",
    "updated_at": "2023-01-01T00:00:00Z"
  }
  ```
- 404: Task not found or user mismatch
- 500: Internal server error

---

### PUT /api/{user_id}/tasks/{id}
**Description**: Update a specific task for a user

**Parameters**:
- user_id (path): UUID of the user
- id (path): UUID of the task to update

**Headers**:
- Content-Type: application/json

**Request Body**:
```json
{
  "title": "Updated task title",
  "description": "Updated task description or null",
  "completed": true
}
```

**Response**:
- 200: Success
  ```json
  {
    "id": "uuid-string",
    "title": "Updated task title",
    "description": "Updated task description or null",
    "completed": true,
    "user_id": "uuid-string",
    "created_at": "2023-01-01T00:00:00Z",
    "updated_at": "2023-01-02T00:00:00Z"
  }
  ```
- 400: Invalid input data
- 404: Task not found or user mismatch
- 422: Validation error
- 500: Internal server error

---

### DELETE /api/{user_id}/tasks/{id}
**Description**: Delete a specific task for a user

**Parameters**:
- user_id (path): UUID of the user
- id (path): UUID of the task to delete

**Headers**: None

**Request Body**: None

**Response**:
- 204: Success (No Content)
- 404: Task not found or user mismatch
- 500: Internal server error

---

### PATCH /api/{user_id}/tasks/{id}/complete
**Description**: Toggle the completion status of a specific task

**Parameters**:
- user_id (path): UUID of the user
- id (path): UUID of the task to update

**Headers**:
- Content-Type: application/json

**Request Body**:
```json
{
  "completed": true
}
```

**Response**:
- 200: Success
  ```json
  {
    "id": "uuid-string",
    "title": "Task title",
    "description": "Task description or null",
    "completed": true,
    "user_id": "uuid-string",
    "created_at": "2023-01-01T00:00:00Z",
    "updated_at": "2023-01-02T00:00:00Z"
  }
  ```
- 400: Invalid input data
- 404: Task not found or user mismatch
- 422: Validation error
- 500: Internal server error