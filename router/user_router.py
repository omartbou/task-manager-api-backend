from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from repository.task_repository import TaskRepository
from services.task_service import TaskService
from schemas.task import TaskCreate, TaskResponse
from repository.user_repository import UserRepository
from services.user_service import UserService
from schemas.user import UserCreate, UserResponse
from utils.auth import get_current_user  # Import the same dependency

router = APIRouter(prefix="/users", tags=["Users & Tasks"])


@router.post("/register", response_model=UserResponse)
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    repo = UserRepository(db)
    service = UserService(repo)

    # Check if username already exists
    if repo.get_by_username(user.username):
        raise HTTPException(status_code=400, detail="Username already registered")

    # Check if email already exists
    if repo.get_user_by_email(user.email):
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = service.create_user(user)
    return new_user


@router.post("/tasks/", response_model=TaskResponse)
def create_task(
        task: TaskCreate,
        db: Session = Depends(get_db),
        current_user: dict = Depends(get_current_user)  # Using the same dependency
):
    service = TaskService(TaskRepository(db))
    return service.create(task, user_id=current_user["user_id"])


@router.get("/tasks/", response_model=List[TaskResponse])
def get_tasks(
        db: Session = Depends(get_db),
        current_user: dict = Depends(get_current_user)  # Using the same dependency
):
    service = TaskService(TaskRepository(db))
    return service.get_tasks(
        user_id=current_user["user_id"],
        is_admin=current_user["is_admin"]
    )