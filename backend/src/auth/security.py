import secrets
import string
from typing import Optional
from datetime import datetime, timedelta
import hashlib
import hmac
from ..config import settings


def generate_random_string(length: int = 32) -> str:
    """
    Generate a cryptographically secure random string.

    Args:
        length: Length of the string to generate (default: 32)

    Returns:
        Random string of specified length
    """
    alphabet = string.ascii_letters + string.digits
    return ''.join(secrets.choice(alphabet) for _ in range(length))


def generate_verification_token() -> str:
    """
    Generate a secure token for email verification or password reset.

    Returns:
        Secure random token string
    """
    return generate_random_string(32)


def hash_token(token: str) -> str:
    """
    Hash a token using SHA-256 for secure storage.

    Args:
        token: Token string to hash

    Returns:
        SHA-256 hash of the token as hex string
    """
    return hashlib.sha256(token.encode()).hexdigest()


def verify_token_hash(token: str, hashed_token: str) -> bool:
    """
    Verify a token against its hash using constant-time comparison.

    Args:
        token: Token string to verify
        hashed_token: Expected hash of the token

    Returns:
        True if token matches hash, False otherwise
    """
    token_hash = hashlib.sha256(token.encode()).hexdigest()
    return hmac.compare_digest(token_hash, hashed_token)


def is_token_expired(timestamp: datetime, max_age_hours: int = 24) -> bool:
    """
    Check if a token has expired based on its creation timestamp.

    Args:
        timestamp: Datetime when the token was created
        max_age_hours: Maximum age of the token in hours (default: 24)

    Returns:
        True if token is expired, False otherwise
    """
    expiry_time = timestamp + timedelta(hours=max_age_hours)
    return datetime.utcnow() > expiry_time


def sanitize_input(input_str: str, max_length: int = 100) -> str:
    """
    Sanitize user input by limiting length and removing potentially harmful characters.

    Args:
        input_str: Input string to sanitize
        max_length: Maximum allowed length (default: 100)

    Returns:
        Sanitized string
    """
    if input_str is None:
        return ""

    # Limit length
    sanitized = input_str[:max_length]

    # Remove null bytes and other potentially harmful characters
    sanitized = sanitized.replace('\x00', '')

    return sanitized


def validate_email_format(email: str) -> bool:
    """
    Basic email format validation.

    Args:
        email: Email string to validate

    Returns:
        True if email format is valid, False otherwise
    """
    if not email or '@' not in email or '.' not in email.split('@')[-1]:
        return False

    # Additional checks could be added here
    return len(email) <= 255  # Standard email length limit


def get_rate_limit_key(identifier: str, resource: str) -> str:
    """
    Generate a rate limit key for a specific user and resource.

    Args:
        identifier: User identifier (IP, user_id, etc.)
        resource: Resource being accessed (endpoint, action, etc.)

    Returns:
        Rate limit key string
    """
    return f"rate_limit:{resource}:{identifier}"


def generate_csrf_token() -> str:
    """
    Generate a CSRF token for form submissions.

    Returns:
        Secure CSRF token string
    """
    return generate_random_string(64)


def verify_csrf_token(token: str, expected_token: str) -> bool:
    """
    Verify a CSRF token using constant-time comparison.

    Args:
        token: Token to verify
        expected_token: Expected token value

    Returns:
        True if tokens match, False otherwise
    """
    return hmac.compare_digest(token, expected_token)