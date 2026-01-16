from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import HTTPException, status
import os
import uuid

from ..config import settings


def get_pwd_context():
    """Lazy initialization of password context to avoid import-time bcrypt issues."""
    return CryptContext(schemes=["bcrypt"], deprecated="auto", bcrypt__rounds=12)


def normalize_password(password: str) -> bytes:
    """
    Normalize a password to ensure it meets bcrypt requirements.
    - Encode to UTF-8 bytes
    - Safely truncate to 72 bytes maximum
    - Return as bytes

    Args:
        password: Plain text password to normalize

    Returns:
        Normalized password bytes safe for bcrypt
    """
    # Convert to UTF-8 bytes
    password_bytes = password.encode('utf-8')

    # Truncate to 72 bytes maximum
    if len(password_bytes) > 72:
        password_bytes = password_bytes[:72]

        # If we truncated in the middle of a multi-byte UTF-8 character,
        # we need to handle this safely by finding the last complete character
        # Try to decode, and if it fails, remove bytes until it succeeds
        while len(password_bytes) > 0:
            try:
                # Successfully decoded, so we have a valid UTF-8 byte sequence
                password_bytes.decode('utf-8')
                break  # Found a valid sequence
            except UnicodeDecodeError:
                # Remove the last byte and try again
                password_bytes = password_bytes[:-1]

    return password_bytes


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """
    Create a new access token with the provided data and expiration time.

    Args:
        data: Dictionary containing the data to encode in the token
        expires_delta: Optional timedelta for token expiration (defaults to 7 days)

    Returns:
        Encoded JWT token as string
    """
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        # Default to 7 days if no expiration is provided
        expire = datetime.utcnow() + timedelta(days=7)

    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.secret_key, algorithm=settings.algorithm)
    return encoded_jwt


def verify_token(token: str) -> dict:
    """
    Verify a JWT token and return the payload if valid.

    Args:
        token: JWT token string to verify

    Returns:
        Decoded token payload as dictionary

    Raises:
        HTTPException: If token is invalid or expired
    """
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate credentials"
            )
        return payload
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials"
        )


def get_password_hash(password: str) -> str:
    """
    Hash a password using bcrypt.

    Args:
        password: Plain text password to hash

    Returns:
        Hashed password string
    """
    # Normalize the password to ensure it meets bcrypt requirements
    normalized_password_bytes = normalize_password(password)

    # Pass the bytes directly to bcrypt
    try:
        pwd_context = get_pwd_context()
        return pwd_context.hash(normalized_password_bytes)
    except Exception as e:
        # Log the error for debugging
        print(f"Bcrypt error: {e}")
        # Re-raise with a more informative message
        raise ValueError("Password hashing failed. Please check bcrypt installation.") from e


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a plain password against a hashed password.
    Note: This function normalizes the input password to handle the 72-byte bcrypt limit.
    This ensures consistent behavior with how passwords are stored.

    Args:
        plain_password: Plain text password to verify
        hashed_password: Previously hashed password to compare against

    Returns:
        True if passwords match, False otherwise
    """
    # Normalize the plain password to ensure it meets bcrypt requirements for verification
    # This ensures consistency with how passwords are stored
    normalized_password_bytes = normalize_password(plain_password)
    try:
        pwd_context = get_pwd_context()
        return pwd_context.verify(normalized_password_bytes, hashed_password)
    except Exception as e:
        # Log the error for debugging
        print(f"Bcrypt verification error: {e}")
        # Return False in case of error (failed verification)
        return False


def decode_token_payload(token: str) -> dict:
    """
    Decode a JWT token without verifying it (for debugging purposes only).

    Args:
        token: JWT token string to decode

    Returns:
        Decoded token payload as dictionary
    """
    try:
        # This is only for decoding, not verification - use verify_token for verification
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm], options={"verify_signature": False})
        return payload
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not decode token"
        )