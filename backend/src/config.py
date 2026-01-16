from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    # Database settings - using SQLite for development
    database_url: str = "sqlite:///./task_management.db"

    # Debug settings
    debug: bool = False

    # Authentication settings
    secret_key: str = "your-secret-key-here"
    algorithm: str = "HS256"  # JWT algorithm
    access_token_expire_minutes: int = 10080  # 7 days in minutes
    better_auth_secret: str = "your-super-secret-jwt-key-here"  # For compatibility with Better Auth

    class Config:
        env_file = ".env"


settings = Settings()