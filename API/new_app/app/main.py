from fastapi import FastAPI, HTTPException, Query
from typing import List, Dict, Optional
from pydantic import BaseModel

app = FastAPI()

class Task(BaseModel):
    id: int
    title: str
    completed: bool

tasks: List[Task] = []

@app.get("/tasks", response_model=List[Task])
def get_tasks():
    return tasks

class TaskCreate(BaseModel):
    title: str
    completed: Optional[bool] = False
    
@app.post("/tasks", response_model=Task, status_code=201)
def create_task(task: TaskCreate):
    new_id = tasks[-1].id + 1 if tasks else 1
    new_task = Task(id=new_id, title=task.title, completed=task.completed)
    tasks.append(new_task)
    return new_task

@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, task: TaskCreate):
    for existing_task in tasks:
        if existing_task.id == task_id:
            existing_task.title = task.title
            existing_task.completed = task.completed
            return existing_task
    raise HTTPException(status_code=404, detail="Task not found")

@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    for existing_task in tasks:
        if existing_task.id == task_id:
            tasks.remove(existing_task)
            return
    raise HTTPException(status_code=404, detail="Task not found")