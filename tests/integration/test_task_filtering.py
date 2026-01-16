"""
Integration tests for task filtering functionality
"""
import pytest
from fastapi.testclient import TestClient
from backend.main import app
import uuid


client = TestClient(app)


def test_task_filtering_by_completion_status():
    """Test filtering tasks by completion status"""
    user_id = str(uuid.uuid4())

    # Create some tasks with different completion statuses
    tasks_to_create = [
        {"title": "Incomplete Task 1", "description": "Should be incomplete", "completed": False},
        {"title": "Complete Task 1", "description": "Should be complete", "completed": True},
        {"title": "Incomplete Task 2", "description": "Should be incomplete", "completed": False},
        {"title": "Complete Task 2", "description": "Should be complete", "completed": True},
    ]

    # Create all tasks
    for task_data in tasks_to_create:
        response = client.post(f"/api/{user_id}/tasks", json=task_data)
        assert response.status_code == 201

    # Test filtering by completed=True
    response = client.get(f"/api/{user_id}/tasks?completed=true")
    assert response.status_code == 200
    completed_tasks = response.json()
    assert len(completed_tasks) == 2
    for task in completed_tasks:
        assert task["completed"] is True

    # Test filtering by completed=False
    response = client.get(f"/api/{user_id}/tasks?completed=false")
    assert response.status_code == 200
    incomplete_tasks = response.json()
    assert len(incomplete_tasks) == 2
    for task in incomplete_tasks:
        assert task["completed"] is False

    # Test no filter (all tasks)
    response = client.get(f"/api/{user_id}/tasks")
    assert response.status_code == 200
    all_tasks = response.json()
    assert len(all_tasks) == 4


def test_task_search_functionality():
    """Test searching tasks by title or description"""
    user_id = str(uuid.uuid4())

    # Create tasks with different titles and descriptions
    tasks_to_create = [
        {"title": "Shopping Groceries", "description": "Buy food items"},
        {"title": "Work Meeting", "description": "Team sync meeting"},
        {"title": "Shopping Clothes", "description": "Buy new clothes"},
        {"title": "Personal Exercise", "description": "Morning workout routine"},
    ]

    # Create all tasks
    for task_data in tasks_to_create:
        response = client.post(f"/api/{user_id}/tasks", json=task_data)
        assert response.status_code == 201

    # Test searching for "Shopping" in title
    response = client.get(f"/api/{user_id}/tasks?search=Shopping")
    assert response.status_code == 200
    search_results = response.json()
    assert len(search_results) == 2
    for task in search_results:
        assert "Shopping" in task["title"]

    # Test searching for "food" in description
    response = client.get(f"/api/{user_id}/tasks?search=food")
    assert response.status_code == 200
    search_results = response.json()
    assert len(search_results) == 1
    assert "food" in search_results[0]["description"].lower()

    # Test searching for "Meeting" in title
    response = client.get(f"/api/{user_id}/tasks?search=Meeting")
    assert response.status_code == 200
    search_results = response.json()
    assert len(search_results) == 1
    assert "Meeting" in search_results[0]["title"]


def test_combined_filtering_and_searching():
    """Test combining filtering and searching"""
    user_id = str(uuid.uuid4())

    # Create tasks with different combinations
    tasks_to_create = [
        {"title": "Completed Shopping", "description": "Finished grocery list", "completed": True},
        {"title": "Pending Shopping", "description": "Need to buy groceries", "completed": False},
        {"title": "Completed Work", "description": "Finished work tasks", "completed": True},
        {"title": "Pending Work", "description": "Need to do work", "completed": False},
    ]

    # Create all tasks
    for task_data in tasks_to_create:
        response = client.post(f"/api/{user_id}/tasks", json=task_data)
        assert response.status_code == 201

    # Test searching for "Shopping" with completed=True
    response = client.get(f"/api/{user_id}/tasks?search=Shopping&completed=true")
    assert response.status_code == 200
    search_results = response.json()
    assert len(search_results) == 1  # Only "Completed Shopping"
    assert search_results[0]["title"] == "Completed Shopping"
    assert search_results[0]["completed"] is True

    # Test searching for "Work" with completed=False
    response = client.get(f"/api/{user_id}/tasks?search=Work&completed=false")
    assert response.status_code == 200
    search_results = response.json()
    assert len(search_results) == 1  # Only "Pending Work"
    assert search_results[0]["title"] == "Pending Work"
    assert search_results[0]["completed"] is False