# Data Model: Task Management Core

## Overview
This document defines the database schema and data models for the task management system.

## Entity: Task

### Fields
- **id** (UUID, Primary Key, Required)
  - Unique identifier for each task
  - Auto-generated using UUID4
  - Immutable after creation

- **title** (String, Required)
  - Brief description or name of the task
  - Maximum length: 255 characters
  - Cannot be empty or null

- **description** (Text, Optional)
  - Detailed information about the task
  - Variable length, can be null
  - Maximum length: 10,000 characters

- **completed** (Boolean, Required)
  - Status indicating whether the task is completed
  - Default value: False
  - Can be toggled between True/False

- **user_id** (UUID, Required, Foreign Key)
  - Reference to the user who owns the task
  - Links to the User entity
  - Used for user isolation and access control

- **created_at** (DateTime, Required)
  - Timestamp of when the task was created
  - Automatically set on record creation
  - Immutable after creation

- **updated_at** (DateTime, Required)
  - Timestamp of when the task was last modified
  - Automatically updated on record changes
  - Updates on every modification

### Constraints
- **Not Null**: id, title, completed, user_id, created_at, updated_at
- **Check**: title length > 0
- **Default**: completed = False, created_at = now(), updated_at = now()

### Indexes
- **Primary Key**: id
- **Foreign Key**: user_id (for user-specific queries)
- **Secondary**: (user_id, completed) for efficient filtering
- **Secondary**: (user_id, created_at) for chronological ordering

## Entity: User (Reference Only)

### Fields
- **id** (UUID, Primary Key, Required)
  - Unique identifier for each user
  - Auto-generated using UUID4
  - Immutable after creation

### Relationship
- **One-to-Many**: User (1) -> Task (N)
  - Each user can have multiple tasks
  - Each task belongs to exactly one user
  - Tasks are isolated by user_id

## State Transitions

### Task Completion
- **Initial State**: completed = False
- **Transition**: PATCH /api/{user_id}/tasks/{id}/complete
- **Final State**: completed = True (or vice versa)
- **Validation**: Task must exist and belong to user

## Validation Rules

### Task Creation
- title must be provided and not empty
- user_id must reference an existing user
- description, if provided, must not exceed maximum length

### Task Updates
- user_id cannot be changed (immutable ownership)
- title must not be empty if provided
- completed status can be toggled freely

### Task Deletion
- Only the owner (matching user_id) can delete a task
- Task must exist before deletion