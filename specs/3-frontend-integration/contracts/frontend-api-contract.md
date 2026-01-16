# API Contract: Frontend & Integration – Full-Stack User Experience

## Authentication Endpoints (Frontend-facing)

### POST /auth/register
**Description**: Register a new user account via Better Auth integration

**Headers**:
- Content-Type: application/json

**Request Body**:
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

**Response**:
- 200: Success - Account created successfully
  ```json
  {
    "message": "Registration successful. Please verify your email."
  }
  ```
- 400: Bad Request - Invalid input data
- 409: Conflict - Email already exists
- 500: Internal server error

### POST /auth/login
**Description**: Authenticate user and establish session via Better Auth

**Headers**:
- Content-Type: application/json

**Request Body**:
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

**Response**:
- 200: Success - Authentication successful
  ```json
  {
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "token_type": "bearer"
  }
  ```
- 400: Bad Request - Invalid input data
- 401: Unauthorized - Invalid credentials
- 403: Forbidden - Account not verified
- 500: Internal server error

### POST /auth/logout
**Description**: Invalidate user session via Better Auth

**Headers**:
- Authorization: Bearer {access_token}

**Response**:
- 200: Success - Logout successful
  ```json
  {
    "message": "Successfully logged out"
  }
  ```
- 401: Unauthorized - Invalid or expired token
- 500: Internal server error

---

## Protected Task Endpoints (Through Centralized API Client)

### GET /api/{user_id}/tasks
**Description**: Retrieve all tasks for an authenticated user

**Headers**:
- Authorization: Bearer {access_token}

**Parameters**:
- user_id (path): UUID of the authenticated user
- completed (query, optional): Filter by completion status (true/false)
- search (query, optional): Search term for title/description
- limit (query, optional): Maximum number of tasks to return (default: 50)
- offset (query, optional): Number of tasks to skip (default: 0)

**Response**:
- 200: Success - Tasks retrieved successfully
  ```json
  [
    {
      "id": "uuid-string",
      "title": "Task title",
      "description": "Task description or null",
      "completed": false,
      "user_id": "uuid-string",
      "created_at": "2023-01-01T00:00:00Z",
      "updated_at": "2023-01-01T00:00:00Z"
    }
  ]
  ```
- 401: Unauthorized - Missing or invalid token
- 403: Forbidden - user_id in JWT doesn't match user_id in route
- 404: User not found
- 500: Internal server error

### POST /api/{user_id}/tasks
**Description**: Create a new task for an authenticated user

**Headers**:
- Authorization: Bearer {access_token}
- Content-Type: application/json

**Parameters**:
- user_id (path): UUID of the authenticated user

**Request Body**:
```json
{
  "title": "Task title",
  "description": "Task description or null"
}
```

**Response**:
- 201: Created - Task created successfully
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
- 401: Unauthorized - Missing or invalid token
- 403: Forbidden - user_id in JWT doesn't match user_id in route
- 400: Invalid input data
- 404: User not found
- 422: Validation error
- 500: Internal server error

### GET /api/{user_id}/tasks/{task_id}
**Description**: Retrieve a specific task for an authenticated user

**Headers**:
- Authorization: Bearer {access_token}

**Parameters**:
- user_id (path): UUID of the authenticated user
- task_id (path): UUID of the task to retrieve

**Response**:
- 200: Success - Task retrieved successfully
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
- 401: Unauthorized - Missing or invalid token
- 403: Forbidden - user_id in JWT doesn't match user_id in route
- 404: Task not found or user mismatch
- 500: Internal server error

### PUT /api/{user_id}/tasks/{task_id}
**Description**: Update a specific task for an authenticated user

**Headers**:
- Authorization: Bearer {access_token}
- Content-Type: application/json

**Parameters**:
- user_id (path): UUID of the authenticated user
- task_id (path): UUID of the task to update

**Request Body**:
```json
{
  "title": "Updated task title",
  "description": "Updated task description or null",
  "completed": true
}
```

**Response**:
- 200: Success - Task updated successfully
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
- 401: Unauthorized - Missing or invalid token
- 403: Forbidden - user_id in JWT doesn't match user_id in route
- 400: Invalid input data
- 404: Task not found or user mismatch
- 422: Validation error
- 500: Internal server error

### DELETE /api/{user_id}/tasks/{task_id}
**Description**: Delete a specific task for an authenticated user

**Headers**:
- Authorization: Bearer {access_token}

**Parameters**:
- user_id (path): UUID of the authenticated user
- task_id (path): UUID of the task to delete

**Response**:
- 204: Success (No Content) - Task deleted successfully
- 401: Unauthorized - Missing or invalid token
- 403: Forbidden - user_id in JWT doesn't match user_id in route
- 404: Task not found or user mismatch
- 500: Internal server error

### PATCH /api/{user_id}/tasks/{task_id}/complete
**Description**: Toggle the completion status of a specific task

**Headers**:
- Authorization: Bearer {access_token}
- Content-Type: application/json

**Parameters**:
- user_id (path): UUID of the authenticated user
- task_id (path): UUID of the task to update

**Request Body**:
```json
{
  "completed": true
}
```

**Response**:
- 200: Success - Task completion status updated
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
- 401: Unauthorized - Missing or invalid token
- 403: Forbidden - user_id in JWT doesn't match user_id in route
- 400: Invalid input data
- 404: Task not found or user mismatch
- 422: Validation error
- 500: Internal server error

---

## Error Response Format

All authentication and authorization errors follow the same format:

```json
{
  "detail": "Error message explaining what went wrong"
}
```

### Common Error Responses:

- **401 Unauthorized**:
  - Detail: "Could not validate credentials" or "Expired token"
  - Cause: Missing, invalid, or expired JWT token

- **403 Forbidden**:
  - Detail: "User ID in token does not match user ID in request" or "Access forbidden"
  - Cause: JWT token user_id doesn't match the user_id in the request path (user isolation violation)

- **422 Unprocessable Entity**:
  - Detail: "Validation error" with specific validation issues
  - Cause: Request body validation failed

---

## Frontend API Client Contract

### Centralized API Client (`/lib/api.ts`)

#### Interface Definition
```typescript
interface ApiClient {
  get<T>(url: string): Promise<T>;
  post<T, R>(url: string, data: R): Promise<T>;
  put<T, R>(url: string, data: R): Promise<T>;
  delete<T>(url: string): Promise<T>;
  patch<T, R>(url: string, data: R): Promise<T>;
}
```

#### Authentication Integration
- Automatically attaches `Authorization: Bearer {token}` header to all requests
- Handles token refresh if needed
- Intercepts 401 responses and triggers logout flow
- Provides consistent error handling across all API calls

#### Response Handling
- Standardizes loading states
- Handles different response types consistently
- Provides error messages in a uniform format
- Implements retry logic for network failures