from fastapi import FastAPI, HTTPException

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

@app.get("/tasks")
def get_all_tasks():
    return tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    task = next((task for task in tasks if task["id"] == task_id), None)
    if task is None:
        raise HTTPException(status_code=404, detail="Task {task_id} not found")
    return task