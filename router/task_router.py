from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from repository.task_repository import TaskRepository
from services.task_service import TaskService
from schemas.task import TaskCreate, TaskResponse, TaskUpdate  # add TaskUpdate
from utils.auth import get_current_user

router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.post("", response_model=TaskResponse)
def create_task(
    task: TaskCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    service = TaskService(TaskRepository(db))
    return service.create(task, user_id=current_user["user_id"])

@router.get("", response_model=List[TaskResponse])
def get_tasks(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    service = TaskService(TaskRepository(db))
    return service.get_tasks(
        user_id=current_user["user_id"],
        is_admin=current_user["is_admin"]
    )

@router.put("/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    task: TaskUpdate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    service = TaskService(TaskRepository(db))
    updated = service.update(task_id, task)
    if not updated:
        raise HTTPException(status_code=404, detail="Task not found")
    return updated

@router.delete("/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    service = TaskService(TaskRepository(db))
    service.delete(task_id)
    return {"message": "Task deleted"}