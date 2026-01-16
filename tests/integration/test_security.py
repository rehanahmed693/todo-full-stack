"""
Integration tests for security features in Task Management API
"""
import pytest
from fastapi.testclient import TestClient
from backend.main import app
import uuid


client = TestClient(app)


def test_cross_user_access_prevention_integration():
    """Integration test for cross-user access prevention"""
    # Create two different user IDs
    user1_id = str(uuid.uuid4())
    user2_id = str(uuid.uuid4())

    # Create a task for user1
    task_data = {
        "title": "User1's Task",
        "description": "This task belongs to user1"
    }

    response = client.post(f"/api/{user1_id}/tasks", json=task_data)
    assert response.status_code == 201
    task_response = response.json()
    task_id = task_response["id"]
    assert task_response["user_id"] == user1_id

    # Verify user1 can access their own task
    response = client.get(f"/api/{user1_id}/tasks/{task_id}")
    assert response.status_code == 200
    user1_task = response.json()
    assert user1_task["id"] == task_id
    assert user1_task["user_id"] == user1_id

    # Verify user2 cannot access user1's task
    response = client.get(f"/api/{user2_id}/tasks/{task_id}")
    assert response.status_code == 404

    # Verify user2 cannot update user1's task
    update_data = {
        "title": "Attempted update by user2",
        "completed": True
    }
    response = client.put(f"/api/{user2_id}/tasks/{task_id}", json=update_data)
    assert response.status_code == 404

    # Verify user2 cannot delete user1's task
    response = client.delete(f"/api/{user2_id}/tasks/{task_id}")
    assert response.status_code == 404

    # Verify user2 cannot toggle completion status of user1's task
    toggle_data = {
        "completed": True
    }
    response = client.patch(f"/api/{user2_id}/tasks/{task_id}/complete", json=toggle_data)
    assert response.status_code == 404

    # Verify user1 can still access their task after all attempts by user2
    response = client.get(f"/api/{user1_id}/tasks/{task_id}")
    assert response.status_code == 200
    final_task = response.json()
    assert final_task["id"] == task_id
    assert final_task["title"] != "Attempted update by user2"  # Title should not have changed
    assert final_task["user_id"] == user1_id


def test_user_task_isolation_integration():
    """Integration test for user task isolation"""
    user1_id = str(uuid.uuid4())
    user2_id = str(uuid.uuid4())

    # Create tasks for user1
    user1_tasks = [
        {"title": "User1 Task 1", "description": "User1's first task"},
        {"title": "User1 Task 2", "description": "User1's second task"}
    ]

    for task_data in user1_tasks:
        response = client.post(f"/api/{user1_id}/tasks", json=task_data)
        assert response.status_code == 201

    # Create tasks for user2
    user2_tasks = [
        {"title": "User2 Task 1", "description": "User2's first task"},
        {"title": "User2 Task 2", "description": "User2's second task"},
        {"title": "User2 Task 3", "description": "User2's third task"}
    ]

    for task_data in user2_tasks:
        response = client.post(f"/api/{user2_id}/tasks", json=task_data)
        assert response.status_code == 201

    # Verify user1 only sees their own tasks
    response = client.get(f"/api/{user1_id}/tasks")
    assert response.status_code == 200
    user1_retrieved_tasks = response.json()
    assert len(user1_retrieved_tasks) == len(user1_tasks)

    # Verify user2 only sees their own tasks
    response = client.get(f"/api/{user2_id}/tasks")
    assert response.status_code == 200
    user2_retrieved_tasks = response.json()
    assert len(user2_retrieved_tasks) == len(user2_tasks)

    # Verify no cross-contamination
    user1_task_titles = {task["title"] for task in user1_retrieved_tasks}
    user2_task_titles = {task["title"] for task in user2_retrieved_tasks}

    # Sets should be disjoint (no common elements)
    assert user1_task_titles.isdisjoint(user2_task_titles)