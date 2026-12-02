# Kaydee's FastAPI Task API

A simple RESTful Task Management API built with Python and FastAPI that supports full CRUD operations

## To install and run:
Clone the repo, install dependencies, and start server.

Once running, open **`http://127.0.0:8000/docs`** in your preferred browser to go to Swagger UI

## API endpoints:

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Root check returning API name and version |
| `GET` | `/health` | Health check endpoint |
| `GET` | `/tasks` | Retrieve all tasks |
| `GET` | `/tasks/{task_id}` | Retrieve a single task by ID |
| `POST` | `/tasks/` | Create a new task |
| `PUT` | `/tasks/{task_id}` | Update a task's title or status |
| `DELETE` | `/tasks/{task_id}` | Delete a task by ID |

## Example request:

To check if it is live:

```
curl -i http://127.0.0
```

Expected response:

```
HTTP/1.1 200 OK
date: Wed, 02 Dec 2026 14:30:00 GMT
server: uvicorn
content-length: 162
content-type: application/json

[{"id":1,"title":"learn FastAPI","completed":false},{"id":2,"title":"build a Task API","completed":false},{"id":3,"title":"test API endpoints","completed":true}]
```

## Swagger UI Preview

![Screenshot](swagger.png)
