from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError
from src.database import engine, Base
from src.controllers import auth_controller, project_controller, task_controller
from src.seed import run_seed
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create tables
logger.info("Creating database tables...")
Base.metadata.create_all(bind=engine)

# Run seed data
logger.info("Running data seeding...")
run_seed()

app = FastAPI(title="Project Management API")

@app.exception_handler(IntegrityError)
async def sqlalchemy_integrity_error_handler(request: Request, exc: IntegrityError):
    return JSONResponse(
        status_code=409,
        content={"error": "Database integrity error. A resource with these details might already exist or a constraint was violated."},
    )

app.include_router(auth_controller.router)
app.include_router(project_controller.router)
app.include_router(task_controller.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Project Management API. Please check /docs for Swagger UI."}
