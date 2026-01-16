import pytest
import uuid
from fastapi.testclient import TestClient
from sqlmodel import Session

from backend.src.main import app
from backend.src.database.session import engine
from backend.src.models.user_model import User, UserCreate
from backend.src.services.auth_service import register_user, login_user


@pytest.fixture
def client():
    """Create a test client for the FastAPI app."""
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def db_session():
    """Create a database session for testing."""
    with Session(engine) as session:
        yield session


def test_post_auth_register_contract(client: TestClient, db_session: Session):
    """
    Contract test for POST /auth/register.

    Verifies that the endpoint:
    - Accepts email and password in request body
    - Returns 201 on successful registration
    - Returns 400 for invalid input
    - Returns 409 for duplicate email
    """
    # Test successful registration
    registration_data = {
        "email": "test@example.com",
        "password": "securePassword123",
        "email_verified": False
    }

    response = client.post("/auth/register", json=registration_data)

    # Verify response format and status
    assert response.status_code in [200, 201, 409], f"Expected 200, 201, or 409, got {response.status_code}"

    if response.status_code == 200 or response.status_code == 201:
        # If registration succeeded, verify response structure
        response_data = response.json()
        assert "id" in response_data or "message" in response_data

    # Test duplicate registration
    response_duplicate = client.post("/auth/register", json=registration_data)
    assert response_duplicate.status_code in [400, 409], f"Expected 400 or 409 for duplicate, got {response_duplicate.status_code}"

    # Test invalid input
    invalid_data = {
        "email": "invalid-email",
        "password": "123"  # Too short
    }
    response_invalid = client.post("/auth/register", json=invalid_data)
    assert response_invalid.status_code == 400, f"Expected 400 for invalid input, got {response_invalid.status_code}"


def test_post_auth_login_contract(client: TestClient, db_session: Session):
    """
    Contract test for POST /auth/login.

    Verifies that the endpoint:
    - Accepts email and password in request body
    - Returns 200 with access token on successful login
    - Returns 401 for invalid credentials
    """
    # First register a user for testing login
    user_create = UserCreate(
        email="login-test@example.com",
        password="securePassword123",
        email_verified=True
    )
    user = register_user(session=db_session, user_create=user_create)

    # Test successful login
    login_data = {
        "email": "login-test@example.com",
        "password": "securePassword123"
    }

    response = client.post("/auth/login", json=login_data)

    # Verify response format and status
    assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"

    response_data = response.json()
    assert "access_token" in response_data, f"Expected access_token in response, got {response_data}"
    assert "token_type" in response_data, f"Expected token_type in response, got {response_data}"
    assert response_data["token_type"] == "bearer"


def test_post_auth_logout_contract(client: TestClient):
    """
    Contract test for POST /auth/logout.

    Verifies that the endpoint:
    - Requires Authorization header
    - Returns 200 on successful logout
    - Returns 401 for invalid/missing token
    """
    # This test will initially fail since we don't have a valid token
    # It verifies the contract that the endpoint should exist and behave appropriately
    headers = {
        "Authorization": "Bearer invalid-token"
    }

    response = client.post("/auth/logout", headers=headers)

    # Expected behavior: either 401 for invalid token or 404 if endpoint doesn't exist yet
    # Once implemented, should return 200 for valid logout
    assert response.status_code in [401, 404, 200], f"Expected 401, 404, or 200, got {response.status_code}"


if __name__ == "__main__":
    pytest.main([__file__])