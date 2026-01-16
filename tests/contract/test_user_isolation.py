"""
Contract tests for user isolation in Task Management API
"""
import pytest
from fastapi.testclient import TestClient
from backend.main import app
import uuid


client = TestClient(app)


def test_user_isolation_contract():
    """Test that users can only access their own tasks"""
    # Create two different user IDs
    user1_id = str(uuid.uuid4())
    user2_id = str(uuid.uuid4())

    # Create a task for user1
    task_data = {
        "title": "User1's Task",
        "description": "Task belonging to user1"
    }

    # Create task for user1
    response = client.post(f"/api/{user1_id}/tasks", json=task_data)
    assert response.status_code == 201
    task_response = response.json()
    task_id = task_response["id"]

    # Try to access the task as user2 (should fail)
    response = client.get(f"/api/{user2_id}/tasks/{task_id}")

    # Should return 404 since user2 doesn't own the task
    assert response.status_code == 404


def test_cross_user_access_prevention():
    """Test that one user cannot access another user's tasks"""
    user1_id = str(uuid.uuid4())
    user2_id = str(uuid.uuid4())

    # Create a task for user1
    task_data = {
        "title": "Private Task",
        "description": "This should only be accessible by user1"
    }

    response = client.post(f"/api/{user1_id}/tasks", json=task_data)
    assert response.status_code == 201

    # Get user1's tasks
    response = client.get(f"/api/{user1_id}/tasks")
    assert response.status_code == 200
    user1_tasks = response.json()
    original_task_count = len(user1_tasks)

    # User2 should not see user1's task
    response = client.get(f"/api/{user2_id}/tasks")
    assert response.status_code == 200
    user2_tasks = response.json()

    # User2 should have no tasks (empty list)
    assert len(user2_tasks) == 0

    # And user1 should still have the original task count
    response = client.get(f"/api/{user1_id}/tasks")
    assert response.status_code == 200
    user1_tasks_after = response.json()
    assert len(user1_tasks_after) == original_task_count