from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from src.repositories.repositories import UserRepository, ProjectRepository, TaskRepository
from src.schemas import schemas
from src.core.security import verify_password, create_access_token
from src.models.models import User, Project

class AuthService:
    def __init__(self, db: Session):
        self.user_repo = UserRepository(db)

    def register_user(self, user: schemas.UserCreate):
        existing_user = self.user_repo.get_by_email(user.email)
        if existing_user:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already in use")
        return self.user_repo.create(user)

    def authenticate_user(self, user: schemas.UserCreate):
        db_user = self.user_repo.get_by_email(user.email)
        if not db_user or not verify_password(user.password, db_user.password_hash):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
        
        access_token = create_access_token(subject=db_user.id)
        return schemas.Token(access_token=access_token, token_type="bearer")

class ProjectService:
    def __init__(self, db: Session):
        self.project_repo = ProjectRepository(db)

    def create_project(self, project: schemas.ProjectCreate, current_user: User):
        return self.project_repo.create(project, current_user.id)

    def get_user_projects(self, current_user: User, skip: int = 0, limit: int = 100):
        return self.project_repo.get_all_by_owner(current_user.id, skip, limit)

    def get_project(self, project_id: int, current_user: User):
        project = self.project_repo.get_by_id(project_id)
        if not project:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
        if project.owner_id != current_user.id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to access this project")
        return project

    def update_project(self, project_id: int, update_data: schemas.ProjectUpdate, current_user: User):
        project = self.get_project(project_id, current_user)
        return self.project_repo.update(project, update_data)

    def delete_project(self, project_id: int, current_user: User):
        project = self.get_project(project_id, current_user)
        self.project_repo.delete(project)

class TaskService:
    def __init__(self, db: Session):
        self.task_repo = TaskRepository(db)
        self.project_repo = ProjectRepository(db)

    def _verify_project_access(self, project_id: int, current_user: User):
        project = self.project_repo.get_by_id(project_id)
        if not project:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
        if project.owner_id != current_user.id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to access this project")
        return project

    def _verify_task_access(self, task_id: int, current_user: User):
        task = self.task_repo.get_by_id(task_id)
        if not task:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
        self._verify_project_access(task.project_id, current_user)
        return task

    def create_task(self, task: schemas.TaskCreate, project_id: int, current_user: User):
        self._verify_project_access(project_id, current_user)
        return self.task_repo.create(task, project_id)

    def get_project_tasks(self, project_id: int, current_user: User, skip: int = 0, limit: int = 100):
        self._verify_project_access(project_id, current_user)
        return self.task_repo.get_all_by_project(project_id, skip, limit)

    def get_task(self, task_id: int, current_user: User):
        return self._verify_task_access(task_id, current_user)

    def update_task(self, task_id: int, update_data: schemas.TaskUpdate, current_user: User):
        task = self._verify_task_access(task_id, current_user)
        return self.task_repo.update(task, update_data)

    def delete_task(self, task_id: int, current_user: User):
        task = self._verify_task_access(task_id, current_user)
        self.task_repo.delete(task)
