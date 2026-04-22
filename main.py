from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional, List

app = FastAPI()

# Task model
class Task(BaseModel):
    id: Optional[int] = None
    title: str
    description: Optional[str] = None
    status: str = "pending"
    priority: str = "low"

# In-memory storage
tasks: List[Task] = []

@app.get("/")
def home():
    return {"message": "Smart Task API is running 🚀"}


@app.post("/tasks")
def create_task(task: Task):
    task.id = len(tasks) + 1
    tasks.append(task)
    return {"status": "success", "data": task}