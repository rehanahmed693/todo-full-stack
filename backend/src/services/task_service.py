from sqlmodel import Session, select
from ..models.task_model import Task, TaskCreate, TaskUpdate, TaskPublic
from ..database.session import get_session
from typing import List, Optional
import uuid
from datetime import datetime
from ..api.logging_config import logger


def create_task(*, session: Session, user_id: uuid.UUID, task_in: TaskCreate) -> TaskPublic:
    """
    Create a new task for a specific user.
    """
    logger.info(f"Creating task for user {user_id}")
    task = Task(
        title=task_in.title,
        description=task_in.description,
        completed=task_in.completed,
        user_id=user_id
    )
    session.add(task)
    session.commit()
    session.refresh(task)
    logger.info(f"Task {task.id} created successfully for user {user_id}")
    return TaskPublic(
        id=task.id,
        title=task.title,
        description=task.description,
        completed=task.completed,
        user_id=task.user_id,
        created_at=task.created_at,
        updated_at=task.updated_at
    )


def validate_user_owns_task(*, session: Session, user_id: uuid.UUID, task_id: uuid.UUID) -> bool:
    """
    Validate that a user owns a specific task.
    """
    logger.info(f"Validating user {user_id} owns task {task_id}")
    statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    task = session.exec(statement).first()
    is_valid = task is not None
    if not is_valid:
        logger.warning(f"User {user_id} does not own task {task_id}")
    else:
        logger.info(f"User {user_id} owns task {task_id}")
    return is_valid


def get_task_by_id(*, session: Session, user_id: uuid.UUID, task_id: uuid.UUID) -> Optional[TaskPublic]:
    """
    Retrieve a specific task by ID for a user.
    """
    logger.info(f"Retrieving task {task_id} for user {user_id}")
    statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    task = session.exec(statement).first()
    if task:
        logger.info(f"Task {task_id} retrieved successfully for user {user_id}")
        return TaskPublic(
            id=task.id,
            title=task.title,
            description=task.description,
            completed=task.completed,
            user_id=task.user_id,
            created_at=task.created_at,
            updated_at=task.updated_at
        )
    logger.warning(f"Task {task_id} not found for user {user_id}")
    return None


def get_tasks(*, session: Session, user_id: uuid.UUID, completed: Optional[bool] = None,
              limit: int = 50, offset: int = 0, search: Optional[str] = None) -> List[TaskPublic]:
    """
    Retrieve all tasks for a specific user, with optional filtering.
    """
    logger.info(f"Retrieving tasks for user {user_id}, completed={completed}, limit={limit}, offset={offset}, search={search}")
    statement = select(Task).where(Task.user_id == user_id)

    if completed is not None:
        statement = statement.where(Task.completed == completed)

    if search:
        # Add search functionality by title and description
        statement = statement.where(
            (Task.title.ilike(f"%{search}%")) |
            (Task.description.ilike(f"%{search}%")) if Task.description is not None else Task.title.ilike(f"%{search}%")
        )

    statement = statement.offset(offset).limit(limit)

    tasks = session.exec(statement).all()
    task_list = [
        TaskPublic(
            id=task.id,
            title=task.title,
            description=task.description,
            completed=task.completed,
            user_id=task.user_id,
            created_at=task.created_at,
            updated_at=task.updated_at
        )
        for task in tasks
    ]
    logger.info(f"Retrieved {len(task_list)} tasks for user {user_id}")
    return task_list


def get_tasks_by_title(*, session: Session, user_id: uuid.UUID, title_search: str) -> List[TaskPublic]:
    """
    Retrieve tasks for a specific user by title search.
    """
    logger.info(f"Searching tasks for user {user_id} by title: {title_search}")
    statement = select(Task).where(
        Task.user_id == user_id,
        Task.title.ilike(f"%{title_search}%")
    )

    tasks = session.exec(statement).all()
    task_list = [
        TaskPublic(
            id=task.id,
            title=task.title,
            description=task.description,
            completed=task.completed,
            user_id=task.user_id,
            created_at=task.created_at,
            updated_at=task.updated_at
        )
        for task in tasks
    ]
    logger.info(f"Found {len(task_list)} tasks matching title '{title_search}' for user {user_id}")
    return task_list


def update_task(*, session: Session, user_id: uuid.UUID, task_id: uuid.UUID, task_in: TaskUpdate) -> Optional[TaskPublic]:
    """
    Update a specific task for a user.
    """
    logger.info(f"Updating task {task_id} for user {user_id}")
    statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    task = session.exec(statement).first()

    if not task:
        logger.warning(f"Task {task_id} not found for user {user_id}")
        return None

    # Update only the fields that are provided
    update_data = task_in.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(task, field, value)

    # Update the updated_at timestamp
    task.updated_at = datetime.utcnow()

    session.add(task)
    session.commit()
    session.refresh(task)

    logger.info(f"Task {task_id} updated successfully for user {user_id}")
    return TaskPublic(
        id=task.id,
        title=task.title,
        description=task.description,
        completed=task.completed,
        user_id=task.user_id,
        created_at=task.created_at,
        updated_at=task.updated_at
    )


def delete_task(*, session: Session, user_id: uuid.UUID, task_id: uuid.UUID) -> bool:
    """
    Delete a specific task for a user.
    """
    logger.info(f"Deleting task {task_id} for user {user_id}")
    statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    task = session.exec(statement).first()

    if not task:
        logger.warning(f"Task {task_id} not found for user {user_id}")
        return False

    session.delete(task)
    session.commit()
    logger.info(f"Task {task_id} deleted successfully for user {user_id}")
    return True


def toggle_task_completion(*, session: Session, user_id: uuid.UUID, task_id: uuid.UUID, completed: bool) -> Optional[TaskPublic]:
    """
    Toggle the completion status of a specific task.
    """
    logger.info(f"Toggling completion status for task {task_id} for user {user_id}, setting to {completed}")
    statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    task = session.exec(statement).first()

    if not task:
        logger.warning(f"Task {task_id} not found for user {user_id}")
        return None

    task.completed = completed
    task.updated_at = datetime.utcnow()

    session.add(task)
    session.commit()
    session.refresh(task)

    logger.info(f"Task {task_id} completion status updated successfully for user {user_id}")
    return TaskPublic(
        id=task.id,
        title=task.title,
        description=task.description,
        completed=task.completed,
        user_id=task.user_id,
        created_at=task.created_at,
        updated_at=task.updated_at
    )