from datetime import datetime, timezone
from enum import Enum

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(
    title="Task Manager API",
    description="A simple REST API to create, read, update, and delete tasks.",
    version="1.0.0",
)


class Status(str, Enum):
    todo = "todo"
    in_progress = "in_progress"
    done = "done"


class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    status: Status = Status.todo


class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    status: Status | None = None


class Task(TaskCreate):
    id: int
    created_at: datetime


# In-memory storage (resets when the server restarts)
tasks: dict[int, Task] = {}
next_id = 1


@app.get("/", tags=["Health"])
def root():
    return {"message": "Task Manager API is running"}


@app.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED, tags=["Tasks"])
def create_task(payload: TaskCreate):
    global next_id
    task = Task(id=next_id, created_at=datetime.now(timezone.utc), **payload.model_dump())
    tasks[next_id] = task
    next_id += 1
    return task


@app.get("/tasks", response_model=list[Task], tags=["Tasks"])
def list_tasks(status: Status | None = None):
    results = list(tasks.values())
    if status:
        results = [t for t in results if t.status == status]
    return results


@app.get("/tasks/{task_id}", response_model=Task, tags=["Tasks"])
def get_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    return tasks[task_id]


@app.put("/tasks/{task_id}", response_model=Task, tags=["Tasks"])
def update_task(task_id: int, payload: TaskUpdate):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    updated = tasks[task_id].model_copy(update=payload.model_dump(exclude_unset=True))
    tasks[task_id] = updated
    return updated


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Tasks"])
def delete_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    del tasks[task_id]