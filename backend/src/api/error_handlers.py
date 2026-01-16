from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from typing import Dict, Any


class TaskNotFoundError(Exception):
    """Raised when a task is not found"""
    pass


class UserNotAuthorizedError(Exception):
    """Raised when a user is not authorized to access a resource"""
    pass


async def task_not_found_handler(request: Request, exc: TaskNotFoundError) -> JSONResponse:
    return JSONResponse(
        status_code=404,
        content={"detail": "Task not found"}
    )


async def user_not_authorized_handler(request: Request, exc: UserNotAuthorizedError) -> JSONResponse:
    return JSONResponse(
        status_code=403,
        content={"detail": "Not authorized to access this resource"}
    )


async def http_exception_handler(request: Request, exc: HTTPException) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail}
    )


async def validation_error_handler(request: Request, exc: Exception) -> JSONResponse:
    return JSONResponse(
        status_code=422,
        content={"detail": "Validation error", "error": str(exc)}
    )