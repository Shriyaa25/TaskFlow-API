from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from src.schemas import schemas
from src.database import get_db
from src.services.services import ProjectService
from src.api.deps import get_current_user
from src.models.models import User

router = APIRouter(prefix="/api/projects", tags=["projects"])

@router.post("", response_model=schemas.ProjectResponse, status_code=status.HTTP_201_CREATED)
def create_project(project: schemas.ProjectCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    project_service = ProjectService(db)
    return project_service.create_project(project, current_user)

@router.get("", response_model=List[schemas.ProjectResponse])
def get_projects(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    project_service = ProjectService(db)
    return project_service.get_user_projects(current_user, skip, limit)

@router.get("/{project_id}", response_model=schemas.ProjectResponse)
def get_project(project_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    project_service = ProjectService(db)
    return project_service.get_project(project_id, current_user)

@router.put("/{project_id}", response_model=schemas.ProjectResponse)
def update_project(project_id: int, update_data: schemas.ProjectUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    project_service = ProjectService(db)
    return project_service.update_project(project_id, update_data, current_user)

@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_project(project_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    project_service = ProjectService(db)
    project_service.delete_project(project_id, current_user)
