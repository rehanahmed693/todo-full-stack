"""
Unit tests for Task models
"""
import pytest
import uuid
from datetime import datetime
from backend.src.models.task_model import Task, TaskCreate, TaskUpdate, TaskPublic


def test_task_creation():
    """Test creating a Task instance"""
    user_id = uuid.uuid4()
    task = Task(
        title="Test Task",
        description="Test Description",
        completed=False,
        user_id=user_id
    )

    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.completed is False
    assert task.user_id == user_id
    assert task.id is not None  # Should be auto-generated
    assert isinstance(task.created_at, datetime)
    assert isinstance(task.updated_at, datetime)


def test_task_create_schema():
    """Test TaskCreate schema"""
    user_id = uuid.uuid4()
    task_create = TaskCreate(
        title="Test Task",
        description="Test Description",
        completed=False
    )

    assert task_create.title == "Test Task"
    assert task_create.description == "Test Description"
    assert task_create.completed is False


def test_task_update_schema():
    """Test TaskUpdate schema"""
    task_update = TaskUpdate(
        title="Updated Title",
        completed=True
    )

    assert task_update.title == "Updated Title"
    assert task_update.completed is True

    # Test with optional fields
    task_update_partial = TaskUpdate(title="Partial Update")
    assert task_update_partial.title == "Partial Update"
    assert task_update_partial.completed is None  # Should be None for not provided


def test_task_public_schema():
    """Test TaskPublic schema"""
    task_id = uuid.uuid4()
    user_id = uuid.uuid4()
    created_at = datetime.utcnow()
    updated_at = datetime.utcnow()

    task_public = TaskPublic(
        id=task_id,
        title="Test Task",
        description="Test Description",
        completed=True,
        user_id=user_id,
        created_at=created_at,
        updated_at=updated_at
    )

    assert task_public.id == task_id
    assert task_public.title == "Test Task"
    assert task_public.description == "Test Description"
    assert task_public.completed is True
    assert task_public.user_id == user_id
    assert task_public.created_at == created_at
    assert task_public.updated_at == updated_at