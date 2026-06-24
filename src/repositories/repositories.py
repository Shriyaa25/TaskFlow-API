from sqlalchemy.orm import Session
from src.models.models import User, Project, Task
from src.schemas import schemas
from src.core.security import get_password_hash

class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_email(self, email: str):
        return self.db.query(User).filter(User.email == email).first()
    
    def get_by_id(self, user_id: int):
        return self.db.query(User).filter(User.id == user_id).first()

    def create(self, user: schemas.UserCreate):
        hashed_password = get_password_hash(user.password)
        db_user = User(email=user.email, password_hash=hashed_password)
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return db_user

class ProjectRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, project: schemas.ProjectCreate, owner_id: int):
        db_project = Project(**project.model_dump(), owner_id=owner_id)
        self.db.add(db_project)
        self.db.commit()
        self.db.refresh(db_project)
        return db_project

    def get_all_by_owner(self, owner_id: int, skip: int = 0, limit: int = 100):
        return self.db.query(Project).filter(Project.owner_id == owner_id).offset(skip).limit(limit).all()

    def get_by_id(self, project_id: int):
        return self.db.query(Project).filter(Project.id == project_id).first()

    def update(self, db_project: Project, update_data: schemas.ProjectUpdate):
        update_dict = update_data.model_dump(exclude_unset=True)
        for key, value in update_dict.items():
            setattr(db_project, key, value)
        self.db.commit()
        self.db.refresh(db_project)
        return db_project

    def delete(self, db_project: Project):
        self.db.delete(db_project)
        self.db.commit()

class TaskRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, task: schemas.TaskCreate, project_id: int):
        db_task = Task(**task.model_dump(), project_id=project_id)
        self.db.add(db_task)
        self.db.commit()
        self.db.refresh(db_task)
        return db_task

    def get_all_by_project(self, project_id: int, skip: int = 0, limit: int = 100):
        return self.db.query(Task).filter(Task.project_id == project_id).offset(skip).limit(limit).all()

    def get_by_id(self, task_id: int):
        return self.db.query(Task).filter(Task.id == task_id).first()

    def update(self, db_task: Task, update_data: schemas.TaskUpdate):
        update_dict = update_data.model_dump(exclude_unset=True)
        for key, value in update_dict.items():
            setattr(db_task, key, value)
        self.db.commit()
        self.db.refresh(db_task)
        return db_task

    def delete(self, db_task: Task):
        self.db.delete(db_task)
        self.db.commit()
