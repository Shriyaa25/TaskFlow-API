# Containerized Project Management API

This is a RESTful API for project and task management, built with FastAPI, PostgreSQL, and Docker.

## Setup Instructions

1.  Make sure you have Docker and Docker Compose installed.
2.  Navigate to this project's directory (`backend`).
3.  Ensure your `docker-compose.yml` and `.env.example` are present. (You do not need to create a `.env` file explicitly, as the `docker-compose.yml` provides environment variables, but you can copy `.env.example` to `.env` if you run locally without Docker).
4.  Run the following command to start the application:

    ```bash
    docker-compose up --build
    ```

5.  The API will be available at `http://localhost:8000`. You can view the interactive API documentation at `http://localhost:8000/docs`.

## Initial Seeding Data

On startup, if the database is empty, a test user and an initial project are created automatically.

**Test Credentials:**
*   **Email:** testuser@example.com
*   **Password:** password123

Use these credentials to test the login endpoint (`POST /api/auth/login`) and obtain a JWT to access protected routes.

## Endpoints Summary

- **Auth:**
  - `POST /api/auth/register` (Register a new user)
  - `POST /api/auth/login` (Obtain access token)
  - `GET /api/users/me` (Get current user profile)

- **Projects:**
  - `GET /api/projects` (List your projects)
  - `POST /api/projects` (Create project)
  - `GET /api/projects/{id}` (Get specific project)
  - `PUT /api/projects/{id}` (Update specific project)
  - `DELETE /api/projects/{id}` (Delete specific project and its tasks)

- **Tasks:**
  - `POST /api/projects/{project_id}/tasks` (Create a task for a project)
  - `GET /api/projects/{project_id}/tasks` (List tasks for a project)
  - `GET /api/tasks/{id}` (Get specific task)
  - `PUT /api/tasks/{id}` (Update specific task)
  - `DELETE /api/tasks/{id}` (Delete specific task)
