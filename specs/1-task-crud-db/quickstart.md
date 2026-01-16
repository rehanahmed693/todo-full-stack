# Quickstart Guide: Task Management API

## Overview
This guide provides instructions for quickly getting started with the Task Management API.

## Prerequisites
- Python 3.11+
- PostgreSQL database (Neon Serverless recommended)
- Environment configured with DATABASE_URL

## Setup Instructions

### 1. Clone and Install Dependencies
```bash
pip install fastapi sqlmodel uvicorn psycopg2-binary python-multipart
```

### 2. Set Environment Variables
```bash
export DATABASE_URL="postgresql://username:password@host:port/database_name"
```

### 3. Initialize Database
```bash
# Run database migrations or create tables
python -c "from backend.src.database.session import engine; from backend.src.models.task_model import Task; Task.metadata.create_all(engine)"
```

### 4. Start the Server
```bash
uvicorn backend.main:app --reload
```

## API Usage Examples

### Create a Task
```bash
curl -X POST http://localhost:8000/api/123e4567-e89b-12d3-a456-426614174000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Sample Task", "description": "This is a sample task"}'
```

### Get All Tasks for a User
```bash
curl http://localhost:8000/api/123e4567-e89b-12d3-a456-426614174000/tasks
```

### Get a Specific Task
```bash
curl http://localhost:8000/api/123e4567-e89b-12d3-a456-426614174000/tasks/987fb5c4-321a-456d-890e-12345678abcd
```

### Update a Task
```bash
curl -X PUT http://localhost:8000/api/123e4567-e89b-12d3-a456-426614174000/tasks/987fb5c4-321a-456d-890e-12345678abcd \
  -H "Content-Type: application/json" \
  -d '{"title": "Updated Task", "description": "Updated description", "completed": true}'
```

### Delete a Task
```bash
curl -X DELETE http://localhost:8000/api/123e4567-e89b-12d3-a456-426614174000/tasks/987fb5c4-321a-456d-890e-12345678abcd
```

### Complete a Task
```bash
curl -X PATCH http://localhost:8000/api/123e4567-e89b-12d3-a456-426614174000/tasks/987fb5c4-321a-456d-890e-12345678abcd/complete \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'
```

## Testing
Run the following to test the API:

```bash
# Unit tests
pytest tests/unit/

# Integration tests
pytest tests/integration/

# Contract tests
pytest tests/contract/
```

## Troubleshooting

### Common Issues:
- Ensure DATABASE_URL is properly set
- Verify database connectivity
- Check that the user_id in the URL corresponds to an existing user
- Confirm task IDs are valid UUIDs