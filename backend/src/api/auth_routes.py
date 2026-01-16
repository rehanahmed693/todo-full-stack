from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import Any, Dict
import uuid

from ..database.session import get_session
from ..models.user_model import User, UserRegister, UserLogin, UserPublic
from ..services.auth_service import register_user, login_user, logout_user
from ..auth.deps import get_current_user

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", response_model=UserPublic)
def register_user_endpoint(
    *,
    session: Session = Depends(get_session),
    user_register: UserRegister
):
    """
    Register a new user account.

    Args:
        session: Database session
        user_register: User registration data

    Returns:
        UserPublic: Public representation of the created user

    Raises:
        HTTPException: If registration fails (e.g., duplicate email)
    """
    try:
        # Register the user using the service
        db_user = register_user(session=session, user_create=user_register)

        # Return public representation of the user
        return UserPublic(
            id=db_user.id,
            email=db_user.email,
            email_verified=db_user.email_verified,
            created_at=db_user.created_at,
            updated_at=db_user.updated_at
        )
    except ValueError as e:
        # Handle registration errors (e.g., duplicate email, invalid format)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        # Handle unexpected errors
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred during registration"
        )


@router.post("/login")
def login_user_endpoint(
    *,
    session: Session = Depends(get_session),
    user_login: UserLogin
) -> Dict[str, Any]:
    """
    Authenticate user and return JWT token.

    Args:
        session: Database session
        user_login: User login credentials

    Returns:
        Dict: Access token and token type

    Raises:
        HTTPException: If authentication fails
    """
    try:
        # Attempt to login the user
        auth_result = login_user(session=session, user_login=user_login)

        if not auth_result:
            # Authentication failed
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )

        # Return the access token
        return {
            "access_token": auth_result["access_token"],
            "token_type": "bearer"
        }
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        # Handle unexpected errors
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred during login"
        )


@router.post("/logout")
def logout_user_endpoint(
    current_user: dict = Depends(get_current_user)
):
    """
    Invalidate user session (stateless, so just confirms logout).

    Args:
        current_user: Currently authenticated user (from JWT token)

    Returns:
        Dict: Success message
    """
    try:
        # In a stateless JWT system, logout is essentially client-side
        # We can still log the event or perform cleanup if needed
        user_id = current_user.get("sub")
        logout_success = logout_user(user_id=user_id)

        if logout_success:
            return {"message": "Successfully logged out"}
        else:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Logout failed"
            )
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        # Handle unexpected errors
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred during logout"
        )


@router.get("/me", response_model=UserPublic)
def get_current_user_endpoint(
    current_user: dict = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Get information about the currently authenticated user.

    Args:
        current_user: Currently authenticated user (from JWT token)
        session: Database session

    Returns:
        UserPublic: Public representation of the current user
    """
    try:
        # Extract user info from the token
        user_id = current_user.get("sub")

        # Verify that user_id exists
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token: no user ID"
            )

        # Convert to UUID and fetch the user from the database to ensure they exist
        try:
            user_uuid = uuid.UUID(user_id)
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token user ID format"
            )

        # Query the user from the database using the same pattern as in auth_service
        from sqlmodel import select
        db_user = session.exec(select(User).where(User.id == user_uuid)).first()

        if not db_user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found"
            )

        # Return the actual user data from the database
        return UserPublic(
            id=db_user.id,
            email=db_user.email,
            email_verified=db_user.email_verified,
            created_at=db_user.created_at,
            updated_at=db_user.updated_at
        )
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        # Handle unexpected errors
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred while retrieving user info"
        )