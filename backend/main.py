from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import SQLModel
from src.api import task_routes
from src.api.auth_routes import router as auth_router
from src.config import settings
from src.database.session import engine
from src.models.user_model import User
from src.models.task_model import Task


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create all tables when the app starts
    SQLModel.metadata.create_all(bind=engine)
    yield
    # Cleanup when the app shuts down


app = FastAPI(
    title="Task Management API",
    description="A simple task management system with CRUD operations and authentication",
    version="1.0.0",
    debug=settings.debug,
    lifespan=lifespan
)

# Add CORS middleware to allow requests from the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000", "http://localhost:3001", "http://127.0.0.1:3001"],  # Allow frontend origins
    allow_credentials=True,
    allow_methods=["*"],  # Allow all methods (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],  # Allow all headers
)

# Include the auth routes
app.include_router(auth_router)

# Include the task routes
app.include_router(task_routes.router, prefix="/api")


@app.get("/")
def read_root():
    return {"message": "Task Management API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/.well-known/{path:path}")
def well_known_handler(path: str):
    """Handle well-known URLs that may be requested by browsers/extensions"""
    from fastapi.responses import Response
    return Response(status_code=204)  # No content


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)