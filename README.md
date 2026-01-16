# Task Management Backend

A FastAPI-based backend for managing tasks with user isolation, filtering, and search capabilities.

## Features

- Full CRUD operations for tasks
- User isolation (users can only access their own tasks)
- Task filtering by completion status
- Task search by title and description
- Comprehensive logging
- RESTful API design

## Tech Stack

- **Framework**: FastAPI
- **ORM**: SQLModel
- **Database**: PostgreSQL (Neon Serverless compatible)
- **API Documentation**: Automatic Swagger UI and ReDoc

## Installation

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your database URL
   ```

## Running the Application

1. Start the development server:
   ```bash
   uvicorn backend.main:app --reload
   ```

2. The API will be available at `http://localhost:8000`
3. API documentation will be available at `http://localhost:8000/docs`

## API Endpoints

All endpoints follow the pattern `/api/{user_id}/tasks`

- `GET /tasks` - Get all tasks for a user (with optional filtering)
- `POST /tasks` - Create a new task
- `GET /tasks/{task_id}` - Get a specific task
- `PUT /tasks/{task_id}` - Update a specific task
- `DELETE /tasks/{task_id}` - Delete a specific task
- `PATCH /tasks/{task_id}/complete` - Toggle task completion status

## Environment Variables

- `DATABASE_URL` - PostgreSQL database connection string
- `DEBUG` - Enable/disable debug mode (default: false)
- `SECRET_KEY` - Secret key for security purposes

## Testing

Run the tests using pytest:

```bash
# Run all tests
pytest

# Run specific test files
pytest tests/unit/
pytest tests/integration/
pytest tests/contract/
```

## Project Structure

```
backend/
├── main.py                 # FastAPI application entry point
├── src/
│   ├── models/            # SQLModel models
│   │   └── task_model.py
│   ├── services/          # Business logic
│   │   └── task_service.py
│   ├── api/               # API routes and error handling
│   │   ├── task_routes.py
│   │   ├── error_handlers.py
│   │   └── logging_config.py
│   └── database/          # Database session management
│       └── session.py
└── src/
    └── config.py          # Configuration management

tests/
├── unit/                  # Unit tests
├── integration/           # Integration tests
└── contract/              # API contract tests
```