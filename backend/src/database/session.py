from sqlmodel import create_engine, Session
from ..config import settings
import os

# Create the database directory if it doesn't exist
db_path = settings.database_url.replace("sqlite:///", "")
db_dir = os.path.dirname(db_path)
if db_dir and not os.path.exists(db_dir):
    os.makedirs(db_dir)

# Create the database engine
engine = create_engine(
    settings.database_url,
    echo=settings.debug,  # This will log SQL queries in debug mode
    connect_args={"check_same_thread": False} if "sqlite" in settings.database_url else {}  # Required for SQLite
)


def get_session():
    with Session(engine) as session:
        yield session