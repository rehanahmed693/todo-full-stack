#!/usr/bin/env python3
"""
Database initialization script for the Task Management API.
This script creates all necessary tables in the database.
"""

from sqlmodel import SQLModel
from src.database.session import engine
from src.models.user_model import User
from src.models.task_model import Task  # Import all models to register them


def create_tables():
    """Create all database tables."""
    print("Creating database tables...")
    SQLModel.metadata.create_all(bind=engine)
    print("Database tables created successfully!")


if __name__ == "__main__":
    create_tables()