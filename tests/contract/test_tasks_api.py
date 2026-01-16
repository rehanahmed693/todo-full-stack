"""
Contract tests for the Task Management API
"""
import pytest
from fastapi.testclient import TestClient
from backend.main import app
import uuid


client = TestClient(app)


def test_get_tasks_contract():
    """Test GET /api/{user_id}/tasks contract"""
    # Use a random UUID for testing
    user_id = str(uuid.uuid4())

    response = client.get(f"/api/{user_id}/tasks")

    # Should return 200 with empty list
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_create_task_contract():
    """Test POST /api/{user_id}/tasks contract"""
    user_id = str(uuid.uuid4())

    task_data = {
        "title": "Test Task",
        "description": "Test Description"
    }

    response = client.post(f"/api/{user_id}/tasks", json=task_data)

    # Should return 201 with created task
    assert response.status_code == 201
    response_data = response.json()
    assert "id" in response_data
    assert response_data["title"] == task_data["title"]
    assert response_data["description"] == task_data["description"]
    assert response_data["completed"] is False


def test_get_specific_task_contract():
    """Test GET /api/{user_id}/tasks/{id} contract"""
    user_id = str(uuid.uuid4())
    task_id = str(uuid.uuid4())

    response = client.get(f"/api/{user_id}/tasks/{task_id}")

    # Should return 404 since task doesn't exist
    assert response.status_code == 404


def test_update_task_contract():
    """Test PUT /api/{user_id}/tasks/{id} contract"""
    user_id = str(uuid.uuid4())
    task_id = str(uuid.uuid4())

    task_data = {
        "title": "Updated Task",
        "description": "Updated Description",
        "completed": True
    }

    response = client.put(f"/api/{user_id}/tasks/{task_id}", json=task_data)

    # Should return 404 since task doesn't exist
    assert response.status_code == 404


def test_delete_task_contract():
    """Test DELETE /api/{user_id}/tasks/{id} contract"""
    user_id = str(uuid.uuid4())
    task_id = str(uuid.uuid4())

    response = client.delete(f"/api/{user_id}/tasks/{task_id}")

    # Should return 404 since task doesn't exist
    assert response.status_code == 404


def test_toggle_task_completion_contract():
    """Test PATCH /api/{user_id}/tasks/{id}/complete contract"""
    user_id = str(uuid.uuid4())
    task_id = str(uuid.uuid4())

    task_data = {
        "completed": True
    }

    response = client.patch(f"/api/{user_id}/tasks/{task_id}/complete", json=task_data)

    # Should return 404 since task doesn't exist
    assert response.status_code == 404