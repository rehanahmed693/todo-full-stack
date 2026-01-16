# Research: Task Management Core – CRUD & Database Schema

## Overview
This research document outlines the technical decisions and investigations for implementing the task management backend system using FastAPI and SQLModel with Neon Serverless PostgreSQL.

## Technology Stack Analysis

### FastAPI
- **Decision**: Use FastAPI as the web framework
- **Rationale**: High-performance, modern Python web framework with built-in async support, automatic API documentation (Swagger/OpenAPI), and excellent Pydantic integration
- **Alternatives considered**: Flask, Django, Starlette
- **Justification**: FastAPI offers superior performance, automatic validation, and built-in documentation compared to alternatives

### SQLModel
- **Decision**: Use SQLModel as the ORM
- **Rationale**: Created by the same author as FastAPI, combines SQLAlchemy and Pydantic for type-safe database models with validation
- **Alternatives considered**: SQLAlchemy, Tortoise ORM, Peewee
- **Justification**: SQLModel provides seamless integration with FastAPI's Pydantic models and offers both SQL and NoSQL patterns

### Neon Serverless PostgreSQL
- **Decision**: Use Neon Serverless PostgreSQL for database
- **Rationale**: Serverless PostgreSQL with auto-scaling, instant cloning, and improved connection management
- **Alternatives considered**: Traditional PostgreSQL, SQLite, MySQL, Supabase
- **Justification**: Neon's serverless architecture fits well with modern application scaling needs

## Database Schema Design

### Task Model
- **Decision**: Task model with id, title, description, completed status, user_id, timestamps
- **Rationale**: Follows common task management patterns with proper user isolation
- **Fields**:
  - id: UUID primary key
  - title: String (required)
  - description: Text (optional)
  - completed: Boolean (default: False)
  - user_id: UUID foreign key linking to user
  - created_at: DateTime (default: now)
  - updated_at: DateTime (auto-update)

### Indexes
- **Decision**: Add indexes on user_id and completed fields
- **Rationale**: Essential for performance when querying user-specific tasks and filtering by completion status
- **Implementation**: CREATE INDEX ON tasks(user_id) and CREATE INDEX ON tasks(completed)

## API Design Patterns

### REST Endpoint Structure
- **Decision**: Follow RESTful patterns with user-specific endpoints
- **Pattern**: `/api/{user_id}/tasks` for user-specific operations
- **Rationale**: Maintains user isolation at the API level while following REST conventions
- **Alternative**: JWT-based authentication with user extraction from token
- **Consideration**: Current design prepares for JWT implementation in later phases

### HTTP Status Codes
- **Decision**: Use standard HTTP status codes
- **Codes**:
  - 200: Successful GET, PUT, PATCH
  - 201: Successful POST
  - 204: Successful DELETE
  - 400: Bad request (validation error)
  - 404: Resource not found
  - 422: Unprocessable entity
  - 500: Internal server error

## Error Handling Strategy

### Decision: Centralized error handling with consistent JSON responses
- **Rationale**: Provides uniform error reporting across all endpoints
- **Implementation**: Custom exception handlers returning JSON with error details
- **Response Format**: {"detail": "error message", "code": "error_code"}

## Dependency Injection Pattern

### Decision: Use FastAPI's built-in dependency injection for database sessions
- **Rationale**: Ensures proper session lifecycle management and resource cleanup
- **Implementation**: Session dependency generator with try/finally pattern
- **Benefits**: Automatic session closure, transaction rollback on errors

## Security Considerations

### Current Phase (without JWT)
- **Decision**: Use user_id in URL path for user isolation
- **Rationale**: Provides immediate user isolation while preparing for JWT authentication
- **Implementation**: All queries filtered by user_id parameter
- **Future**: Will transition to JWT-based user identification

### Input Validation
- **Decision**: Leverage SQLModel and Pydantic for automatic input validation
- **Rationale**: Provides server-side validation and prevents invalid data entry
- **Implementation**: Field constraints in model definitions

## Configuration Management

### Decision: Use environment variables for configuration
- **Rationale**: Secure and flexible configuration management
- **Variables**: DATABASE_URL, DEBUG, SECRET_KEY
- **Implementation**: pydantic.BaseSettings for type-safe environment parsing