---
name: backend-skill
description: Generate backend routes, handle requests/responses, and connect to databases. Use for API development and server-side logic.
---

# Backend Skill

## Instructions

1. **Route Creation**
   - Define RESTful endpoints (GET, POST, PUT, DELETE)
   - Use proper route naming conventions (`/users`, `/tasks/:id`)
   - Validate incoming request data

2. **Request & Response Handling**
   - Parse JSON request bodies
   - Handle query parameters and URL params
   - Return consistent JSON responses with status codes
   - Handle errors gracefully with descriptive messages

3. **Database Integration**
   - Connect to relational (PostgreSQL, MySQL) or NoSQL (MongoDB) databases
   - Perform CRUD operations
   - Use async/await for asynchronous DB queries
   - Ensure proper connection handling and error logging

4. **Security & Middleware**
   - Sanitize and validate inputs
   - Implement authentication/authorization (JWT, sessions)
   - Use middleware for logging, CORS, and error handling

## Best Practices
- Follow REST naming conventions
- Return proper HTTP status codes (200, 201, 400, 404, 500)
- Keep routes modular and organized
- Avoid blocking operations, use async patterns
- Include meaningful error messages for debugging

## Example Structure
```python
# app.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

# Mock database
db = []

class User(BaseModel):
    id: int
    name: str
    email: str

@app.get("/users", response_model=List[User])
async def get_users():
    return db

@app.post("/users", response_model=User, status_code=201)
async def create_user(user: User):
    db.append(user)
    return user

@app.get("/users/{user_id}", response_model=User)
async def get_user(user_id: int):
    for user in db:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")
