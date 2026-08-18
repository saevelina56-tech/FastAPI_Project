import pytest
from fastapi.testclient import TestClient
from fastapi.encoders import jsonable_encoder
from new_app.app.main import app, tasks, Task

client = TestClient(app)

def test_read_tasks():
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.json() == jsonable_encoder(tasks)

@pytest.mark.parametrize("title", ["New Task", "Task to Update", "Task to Delete"])
def test_create_task(title):
    response = client.post("/tasks", json={"title": title})
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == title
    assert data["completed"] is False
    assert "id" in data

def test_update_task():
    # First, create a task to update
    response = client.post("/tasks", json={"title": "Task to Update"})
    task_id = response.json()["id"]
    # Now, update the task
    response = client.put(f"/tasks/{task_id}", json={"title": "Updated Task", "completed": True})
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Task"
    assert data["completed"] is True

def test_delete_task():
    # First, create a task to delete
    response = client.post("/tasks", json={"title": "Task to Delete"})
    task_id = response.json()["id"]

    # Now, delete the task
    response = client.delete(f"/tasks/{task_id}")
    assert response.status_code == 204

    # Verify the task is deleted
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 405