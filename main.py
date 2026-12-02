from fastapi import (FastAPI, status, HTTPException)

app = FastAPI()


tasks = [
    {"id": 1, "title": "learn FastAPI", "completed": False},
    {"id": 2, "title": "build a Task API", "completed": False},
    {"id": 3, "title": "test API endpoints", "completed": True},
]

@app.get("/")
def hello():
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": "/tasks",
    }

@app.get("/health")
def health():
    return {
        "status": "ok",
    }

@app.post("/tasks/", status_code = status.HTTP_201_CREATED)
def create_task(data: dict):
    title = data.get("title")

    if not title:
        raise HTTPException(status_code = status.HTTP_400_BAD_REQUEST, detail = "Title is required and cannot be empty")

    task_id = len(tasks) + 1
    completed = data.get("completed", False)

    task = {"id": task_id, "title": title, "completed": completed}
    tasks.append(task)

    return task


@app.get("/tasks")
def get_all_tasks():
    return tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    task = next((task for task in tasks if task["id"] == task_id), None)
    if task is None:
        raise HTTPException(status_code=404, detail="Task {task_id} not found")
    return task