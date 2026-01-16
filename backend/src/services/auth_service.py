from sqlmodel import Session, select
from typing import Optional
from datetime import timedelta
import logging
import uuid

from ..models.user_model import User, UserCreate, UserLogin
from ..auth.jwt import create_access_token, get_password_hash, verify_password
from ..auth.security import validate_email_format


def register_user(*, session: Session, user_create: UserCreate) -> User:
    """
    Register a new user in the system.

    Args:
        session: Database session
        user_create: User creation data

    Returns:
        The created User object

    Raises:
        ValueError: If email is invalid or user already exists
    """
    # Validate email format
    if not validate_email_format(user_create.email):
        raise ValueError("Invalid email format")

    # Check if user already exists
    existing_user = session.exec(select(User).where(User.email == user_create.email)).first()
    if existing_user:
        raise ValueError("Email already registered")

    # Create password hash
    password_hash = get_password_hash(user_create.password)

    # Create user object - set email_verified to True by default for new registrations
    db_user = User(
        email=user_create.email,
        password_hash=password_hash,
        email_verified=True  # Set to True by default for new users
    )

    # Add to session and commit
    session.add(db_user)
    session.commit()
    session.refresh(db_user)

    logging.info(f"User registered successfully: {db_user.id}")
    return db_user


def authenticate_user(*, session: Session, email: str, password: str) -> Optional[User]:
    """
    Authenticate a user with provided email and password.

    Args:
        session: Database session
        email: User's email address
        password: User's plain text password

    Returns:
        User object if authentication is successful, None otherwise
    """
    # Find user by email
    user = session.exec(select(User).where(User.email == email)).first()

    # Check if user exists and password is correct
    if not user or not verify_password(password, user.password_hash):
        logging.warning(f"Failed authentication attempt for email: {email}")
        return None

    # Check if email is verified
    if not user.email_verified:
        logging.warning(f"Authentication attempt for unverified email: {email}")
        return None

    logging.info(f"User authenticated successfully: {user.id}")
    return user


def login_user(*, session: Session, user_login: UserLogin) -> Optional[dict]:
    """
    Perform user login and return authentication data.

    Args:
        session: Database session
        user_login: User login credentials

    Returns:
        Dictionary with access token and token type if successful, None otherwise
    """
    user = authenticate_user(
        session=session,
        email=user_login.email,
        password=user_login.password
    )

    if not user:
        return None

    # Create access token
    access_token_expires = timedelta(days=7)  # Token expires in 7 days
    access_token = create_access_token(
        data={"sub": str(user.id), "email": user.email},
        expires_delta=access_token_expires
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user_id": str(user.id),
        "email": user.email
    }


def get_user_by_id(*, session: Session, user_id: uuid.UUID) -> Optional[User]:
    """
    Retrieve a user by their ID.

    Args:
        session: Database session
        user_id: UUID of the user to retrieve

    Returns:
        User object if found, None otherwise
    """
    user = session.get(User, user_id)
    return user


def get_user_by_email(*, session: Session, email: str) -> Optional[User]:
    """
    Retrieve a user by their email.

    Args:
        session: Database session
        email: Email of the user to retrieve

    Returns:
        User object if found, None otherwise
    """
    user = session.exec(select(User).where(User.email == email)).first()
    return user


def update_user_password(*, session: Session, user: User, new_password: str) -> User:
    """
    Update a user's password.

    Args:
        session: Database session
        user: User object to update
        new_password: New plain text password

    Returns:
        Updated User object
    """
    user.password_hash = get_password_hash(new_password)
    session.add(user)
    session.commit()
    session.refresh(user)

    logging.info(f"Password updated for user: {user.id}")
    return user


def verify_user_email(*, session: Session, user: User) -> User:
    """
    Mark a user's email as verified.

    Args:
        session: Database session
        user: User object to update

    Returns:
        Updated User object
    """
    user.email_verified = True
    session.add(user)
    session.commit()
    session.refresh(user)

    logging.info(f"Email verified for user: {user.id}")
    return user


def create_password_reset_token(*, session: Session, user: User) -> str:
    """
    Create a password reset token for a user.

    Args:
        session: Database session
        user: User object for which to create the token

    Returns:
        Password reset token string
    """
    # In a real implementation, you'd create a password reset token
    # For now, we'll just return a placeholder
    import secrets
    reset_token = secrets.token_urlsafe(32)

    # Store the reset token in a database (would need a separate table)
    # For now, we'll just log it
    logging.info(f"Password reset token created for user: {user.id}")

    return reset_token


def logout_user(*, user_id: str) -> bool:
    """
    Perform user logout (stateless, so just indicates successful logout).

    Args:
        user_id: ID of the user logging out

    Returns:
        True indicating successful logout
    """
    logging.info(f"User logged out: {user_id}")
    return True


def refresh_access_token(*, user_id: str, email: str) -> Optional[dict]:
    """
    Refresh an access token for a user.

    Args:
        user_id: ID of the user
        email: Email of the user

    Returns:
        Dictionary with new access token and token type
    """
    # Create new access token
    access_token_expires = timedelta(days=7)  # Token expires in 7 days
    access_token = create_access_token(
        data={"sub": user_id, "email": email},
        expires_delta=access_token_expires
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }