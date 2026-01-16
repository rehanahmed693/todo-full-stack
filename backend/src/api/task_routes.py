from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from typing import List, Optional
import uuid
from ..services.task_service import (
    create_task, get_task_by_id, get_tasks, update_task, delete_task, toggle_task_completion
)
from ..models.task_model import TaskCreate, TaskUpdate, TaskPublic
from ..database.session import get_session
from .error_handlers import TaskNotFoundError, UserNotAuthorizedError
from ..auth.deps import get_current_user, verify_user_id_match


router = APIRouter()


@router.get("/{user_id}/tasks", response_model=List[TaskPublic])
def list_tasks(
    user_id: uuid.UUID,
    completed: Optional[bool] = None,
    search: Optional[str] = None,
    limit: int = 50,
    offset: int = 0,
    current_user: dict = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Retrieve all tasks for a specific user.
    """
    try:
        # Validate user_id format
        if not isinstance(user_id, uuid.UUID):
            raise HTTPException(status_code=400, detail="Invalid user ID format")

        # Verify that the user_id in the token matches the user_id in the route
        verify_user_id_match(current_user.get("sub"), str(user_id))

        tasks = get_tasks(session=session, user_id=user_id, completed=completed, search=search, limit=limit, offset=offset)
        # Return tasks with total count for pagination
        return tasks
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid UUID format")
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/{user_id}/tasks", response_model=TaskPublic, status_code=201)
def create_new_task(
    user_id: uuid.UUID,
    task_in: TaskCreate,
    current_user: dict = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Create a new task for a specific user.
    """
    try:
        # Validate user_id format
        if not isinstance(user_id, uuid.UUID):
            raise HTTPException(status_code=400, detail="Invalid user ID format")

        # Verify that the user_id in the token matches the user_id in the route
        verify_user_id_match(current_user.get("sub"), str(user_id))

        task = create_task(session=session, user_id=user_id, task_in=task_in)
        return task
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid UUID format")
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{user_id}/tasks/{task_id}", response_model=TaskPublic)
def get_specific_task(
    user_id: uuid.UUID,
    task_id: uuid.UUID,
    current_user: dict = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Retrieve a specific task by ID for a user.
    """
    try:
        # Validate user_id and task_id formats
        if not isinstance(user_id, uuid.UUID) or not isinstance(task_id, uuid.UUID):
            raise HTTPException(status_code=400, detail="Invalid UUID format")

        # Verify that the user_id in the token matches the user_id in the route
        verify_user_id_match(current_user.get("sub"), str(user_id))

        task = get_task_by_id(session=session, user_id=user_id, task_id=task_id)
        if not task:
            raise HTTPException(status_code=404, detail="Task not found or user mismatch")
        return task
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid UUID format")
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/{user_id}/tasks/{task_id}", response_model=TaskPublic)
def update_existing_task(
    user_id: uuid.UUID,
    task_id: uuid.UUID,
    task_in: TaskUpdate,
    current_user: dict = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Update a specific task for a user.
    """
    try:
        # Validate user_id and task_id formats
        if not isinstance(user_id, uuid.UUID) or not isinstance(task_id, uuid.UUID):
            raise HTTPException(status_code=400, detail="Invalid UUID format")

        # Verify that the user_id in the token matches the user_id in the route
        verify_user_id_match(current_user.get("sub"), str(user_id))

        task = update_task(session=session, user_id=user_id, task_id=task_id, task_in=task_in)
        if not task:
            raise HTTPException(status_code=404, detail="Task not found or user mismatch")
        return task
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid UUID format")
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{user_id}/tasks/{task_id}", status_code=204)
def delete_existing_task(
    user_id: uuid.UUID,
    task_id: uuid.UUID,
    current_user: dict = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Delete a specific task for a user.
    """
    try:
        # Validate user_id and task_id formats
        if not isinstance(user_id, uuid.UUID) or not isinstance(task_id, uuid.UUID):
            raise HTTPException(status_code=400, detail="Invalid UUID format")

        # Verify that the user_id in the token matches the user_id in the route
        verify_user_id_match(current_user.get("sub"), str(user_id))

        success = delete_task(session=session, user_id=user_id, task_id=task_id)
        if not success:
            raise HTTPException(status_code=404, detail="Task not found or user mismatch")
        return
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid UUID format")
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.patch("/{user_id}/tasks/{task_id}/complete", response_model=TaskPublic)
def toggle_task_complete_status(
    user_id: uuid.UUID,
    task_id: uuid.UUID,
    task_update: TaskUpdate,
    current_user: dict = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Toggle the completion status of a specific task.
    """
    try:
        # Validate user_id and task_id formats
        if not isinstance(user_id, uuid.UUID) or not isinstance(task_id, uuid.UUID):
            raise HTTPException(status_code=400, detail="Invalid UUID format")

        # Verify that the user_id in the token matches the user_id in the route
        verify_user_id_match(current_user.get("sub"), str(user_id))

        # Check if completed field is provided in the patch request
        if task_update.completed is None:
            raise HTTPException(status_code=400, detail="Completed field is required for this operation")

        task = toggle_task_completion(
            session=session,
            user_id=user_id,
            task_id=task_id,
            completed=task_update.completed
        )
        if not task:
            raise HTTPException(status_code=404, detail="Task not found or user mismatch")
        return task
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid UUID format")
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))