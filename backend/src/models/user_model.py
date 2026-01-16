from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime
import uuid


class UserBase(SQLModel):
    """
    Base class for User model containing common fields.
    """
    email: str = Field(unique=True, nullable=False, max_length=255)
    email_verified: bool = Field(default=False)


class User(UserBase, table=True):
    """
    User model representing a registered user in the system.

    Attributes:
        id: Unique identifier for the user (UUID)
        email: User's email address (unique)
        password_hash: Hashed password for authentication
        email_verified: Whether the user's email has been verified
        created_at: Timestamp when the user account was created
        updated_at: Timestamp when the user account was last updated
    """
    __tablename__ = "users"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    password_hash: str = Field(nullable=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


class UserCreate(UserBase):
    """
    Model for creating a new user.

    Attributes:
        email: User's email address
        password: User's plain text password (will be hashed on creation)
        email_verified: Whether the user's email has been verified (defaults to False)
    """
    password: str = Field(min_length=8, max_length=72)  # bcrypt limit
    email_verified: bool = Field(default=False)


class UserUpdate(SQLModel):
    """
    Model for updating user information.

    Attributes:
        email: New email address (optional)
        password: New password (optional, will be hashed)
        email_verified: Updated verification status (optional)
    """
    email: Optional[str] = Field(default=None, max_length=255)
    password: Optional[str] = Field(default=None, min_length=8, max_length=72)  # bcrypt limit
    email_verified: Optional[bool] = Field(default=None)


class UserPublic(UserBase):
    """
    Public representation of a user (without sensitive data).

    Attributes:
        id: Unique identifier for the user
        email: User's email address
        email_verified: Whether the user's email has been verified
        created_at: Timestamp when the user account was created
        updated_at: Timestamp when the user account was last updated
    """
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime


class UserLogin(SQLModel):
    """
    Model for user login credentials.

    Attributes:
        email: User's email address
        password: User's password
    """
    email: str = Field(max_length=255)
    password: str = Field(min_length=8, max_length=72)  # bcrypt limit


class UserRegister(UserCreate):
    """
    Model for user registration.

    Inherits from UserCreate and adds no additional fields.
    """
    pass