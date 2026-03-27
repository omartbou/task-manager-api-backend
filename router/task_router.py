from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from repository.task_repository import TaskRepository
from services.task_service import TaskService
from schemas.task import TaskCreate, TaskResponse
from utils.auth import get_current_user  # Import get_current_user

router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.post("/", response_model=TaskResponse)
def create_task(
    task: TaskCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)  # Fixed: removed the underscore
):
    service = TaskService(TaskRepository(db))
    return service.create(task, user_id=current_user["user_id"])

@router.get("/", response_model=List[TaskResponse])
def get_tasks(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)  # Fixed: using correct function
):
    service = TaskService(TaskRepository(db))
    return service.get_tasks(
        user_id=current_user["user_id"],
        is_admin=current_user["is_admin"]
    )