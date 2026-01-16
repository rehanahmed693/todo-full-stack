# Quickstart Guide: Authentication & Security – JWT-Based User Isolation

## Overview
This guide provides instructions for implementing and using JWT-based authentication with Better Auth and FastAPI.

## Prerequisites
- Python 3.11+
- Node.js 18+ (for frontend)
- PostgreSQL database (Neon Serverless recommended)
- Environment configured with BETTER_AUTH_SECRET

## Backend Setup

### 1. Install Dependencies
```bash
pip install python-jose[cryptography] passlib[bcrypt] python-multipart
```

### 2. Set Environment Variables
```bash
export BETTER_AUTH_SECRET="your-super-secret-jwt-key-here"
export DATABASE_URL="postgresql://username:password@host:port/database_name"
```

### 3. Update FastAPI Application
Add JWT authentication dependencies to your existing task management backend:

```python
# Add to your main.py or security module
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from backend.src.config import settings
import uuid

security = HTTPBearer()

def verify_token(token: str) -> dict:
    """Verify JWT token and return payload"""
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate credentials"
            )
        return payload
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials"
        )

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """Get current user from JWT token"""
    token = credentials.credentials
    user_data = verify_token(token)
    # Convert to user object or return user data
    return user_data
```

### 4. Protect Your Endpoints
Update your existing task endpoints to require authentication:

```python
from fastapi import Depends

@router.get("/tasks", response_model=List[TaskPublic])
def list_tasks(
    current_user: dict = Depends(get_current_user),
    user_id: uuid.UUID,
    completed: Optional[bool] = None,
    search: Optional[str] = None,
    limit: int = 50,
    offset: int = 0,
    session: Session = Depends(get_session)
):
    """
    Retrieve all tasks for an authenticated user.
    """
    # Verify that the user_id in the JWT matches the user_id in the route
    if str(current_user.get("sub")) != str(user_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User ID in token does not match user ID in request"
        )

    # Continue with original logic
    tasks = get_tasks(session=session, user_id=user_id, completed=completed, search=search, limit=limit, offset=offset)
    return tasks
```

## Frontend Setup (Better Auth)

### 1. Install Better Auth
```bash
npm install better-auth
```

### 2. Configure Better Auth
Create a client configuration file:

```javascript
// lib/auth.js
import { createAuthClient } from "better-auth/client";

export const authClient = createAuthClient({
  baseURL: process.env.NEXT_PUBLIC_BASE_URL || "http://localhost:8000",
  // Configure JWT options
  jwt: {
    secret: process.env.BETTER_AUTH_SECRET,
    expiresIn: "7d", // Match backend token expiration
  }
});
```

### 3. Update API Client
Modify your API client to include JWT tokens:

```javascript
// utils/api-client.js
import { authClient } from "@/lib/auth";

class ApiClient {
  constructor() {
    this.baseURL = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000";
  }

  async request(endpoint, options = {}) {
    // Get current session token
    const session = await authClient.getSession();
    const token = session?.accessToken;

    const headers = {
      "Content-Type": "application/json",
      ...options.headers,
    };

    // Add authorization header if token exists
    if (token) {
      headers.Authorization = `Bearer ${token}`;
    }

    const response = await fetch(`${this.baseURL}${endpoint}`, {
      ...options,
      headers,
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    return response.json();
  }

  // Convenience methods for task operations
  getTasks(userId) {
    return this.request(`/api/${userId}/tasks`);
  }

  createTask(userId, taskData) {
    return this.request(`/api/${userId}/tasks`, {
      method: "POST",
      body: JSON.stringify(taskData),
    });
  }

  updateTask(userId, taskId, taskData) {
    return this.request(`/api/${userId}/tasks/${taskId}`, {
      method: "PUT",
      body: JSON.stringify(taskData),
    });
  }

  deleteTask(userId, taskId) {
    return this.request(`/api/${userId}/tasks/${taskId}`, {
      method: "DELETE",
    });
  }
}

export const apiClient = new ApiClient();
```

## Testing Authentication

### 1. Manual Testing
```bash
# Register a user (if using backend auth endpoints)
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "securePassword123"}'

# Login to get JWT token
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "securePassword123"}'
```

### 2. Test Protected Endpoints
```bash
# Use the received token to access protected endpoints
TOKEN="your-jwt-token-here"
curl -X GET http://localhost:8000/api/123e4567-e89b-12d3-a456-426614174000/tasks \
  -H "Authorization: Bearer $TOKEN"
```

### 3. Test Unauthorized Access
```bash
# Attempt to access without token (should return 401)
curl -X GET http://localhost:8000/api/123e4567-e89b-12d3-a456-426614174000/tasks

# Attempt to access another user's data (should return 403)
curl -X GET http://localhost:8000/api/different-user-id/tasks \
  -H "Authorization: Bearer $VALID_TOKEN"
```

## Troubleshooting

### Common Issues:
- Ensure BETTER_AUTH_SECRET is the same in both frontend and backend
- Verify HTTPS in production for secure token transmission
- Check that token expiration times match between frontend and backend
- Confirm that user_id in JWT token matches the user_id in API routes
- Verify that all protected endpoints require authentication

### Debugging Authentication:
- Check that Authorization header is properly formatted: `Bearer <token>`
- Verify JWT token is valid using online JWT decoders
- Confirm secret key is correctly set in environment variables
- Ensure token has not expired