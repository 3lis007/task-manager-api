# Task Manager API

A simple REST API built with **FastAPI** to create, read, update, and delete tasks.

## Features

- Full CRUD operations for tasks
- Data validation with Pydantic
- Filter tasks by status (`todo`, `in_progress`, `done`)
- Interactive documentation generated automatically

## Tech Stack

- Python
- FastAPI
- Uvicorn
- Pydantic

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/task-manager-api.git
cd task-manager-api
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the server

```bash
fastapi dev app/main.py
```

Then open http://127.0.0.1:8000/docs to try the API.

## Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| POST | `/tasks` | Create a task |
| GET | `/tasks` | List tasks (optional `?status=` filter) |
| GET | `/tasks/{task_id}` | Get one task |
| PUT | `/tasks/{task_id}` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

## Notes

Tasks are stored in memory, so they reset when the server restarts. A database (such as SQLite) could also be added if it is wanted.
