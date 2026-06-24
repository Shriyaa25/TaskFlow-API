from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from src.schemas import schemas
from src.database import get_db
from src.services.services import TaskService
from src.api.deps import get_current_user
from src.models.models import User

router = APIRouter(prefix="/api", tags=["tasks"])

@router.post("/projects/{project_id}/tasks", response_model=schemas.TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(project_id: int, task: schemas.TaskCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task_service = TaskService(db)
    return task_service.create_task(task, project_id, current_user)

@router.get("/projects/{project_id}/tasks", response_model=List[schemas.TaskResponse])
def get_project_tasks(project_id: int, skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task_service = TaskService(db)
    return task_service.get_project_tasks(project_id, current_user, skip, limit)

@router.get("/tasks/{task_id}", response_model=schemas.TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task_service = TaskService(db)
    return task_service.get_task(task_id, current_user)

@router.put("/tasks/{task_id}", response_model=schemas.TaskResponse)
def update_task(task_id: int, update_data: schemas.TaskUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task_service = TaskService(db)
    return task_service.update_task(task_id, update_data, current_user)

@router.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task_service = TaskService(db)
    task_service.delete_task(task_id, current_user)
