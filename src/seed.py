import logging
from sqlalchemy.orm import Session
from src.database import SessionLocal, engine, Base
from src.schemas import schemas
from src.services.services import AuthService, ProjectService

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def seed_data(db: Session):
    auth_service = AuthService(db)
    project_service = ProjectService(db)

    # Check if test user exists
    user_repo = auth_service.user_repo
    test_user_email = "testuser@example.com"
    test_user = user_repo.get_by_email(test_user_email)

    if not test_user:
        logger.info("Creating test user...")
        user_create = schemas.UserCreate(email=test_user_email, password="password123")
        test_user = auth_service.register_user(user_create)

        logger.info("Creating initial project for test user...")
        project_create = schemas.ProjectCreate(name="Seed Project", description="This is an automatically generated project.")
        project_service.create_project(project_create, test_user)
        logger.info("Seeding completed successfully.")
    else:
        logger.info("Test user already exists. Skipping seeding.")

def run_seed():
    db = SessionLocal()
    try:
        seed_data(db)
    finally:
        db.close()

if __name__ == "__main__":
    run_seed()
