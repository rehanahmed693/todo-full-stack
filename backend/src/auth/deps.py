from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Dict, Optional
import uuid

from .jwt import verify_token
from ..models.user_model import User

# HTTP Bearer scheme for authentication
security = HTTPBearer()


async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> Dict:
    """
    Dependency to get the current authenticated user from the JWT token.

    Args:
        credentials: HTTP authorization credentials from the request header

    Returns:
        Dictionary containing user information from the token payload

    Raises:
        HTTPException: If the token is invalid or expired
    """
    token = credentials.credentials
    user_data = verify_token(token)
    return user_data


def verify_user_id_match(token_user_id: str, route_user_id: str) -> bool:
    """
    Verify that the user_id in the JWT token matches the user_id in the route/path.

    This is crucial for user isolation to prevent users from accessing other users' data.

    Args:
        token_user_id: User ID extracted from the JWT token
        route_user_id: User ID from the request route/path parameter

    Returns:
        True if user IDs match, raises HTTPException if they don't
    """
    if str(token_user_id) != str(route_user_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User ID in token does not match user ID in request"
        )
    return True


async def get_current_active_user(current_user: dict = Depends(get_current_user)):
    """
    Extended dependency that gets the current user and verifies they are active.

    Args:
        current_user: Dictionary containing user information from the token

    Returns:
        Dictionary containing active user information

    Raises:
        HTTPException: If the user is inactive or other validation fails
    """
    # Additional checks could be added here, such as checking if the user is active
    # For now, we just return the current user data
    return current_user


def require_authenticated_user():
    """
    A wrapper that returns the get_current_user dependency.
    This can be used to make the authentication requirement more explicit in route definitions.
    """
    return Depends(get_current_user)