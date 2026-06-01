from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_project():
    response = client.post("/projects", json={
        "title": "پل شهری",
        "location": "گرگان",
        "start_date": "2024-01-01",
        "budget": 1200000
    })
    assert response.status_code == 200
    assert response.json()["title"] == "پل شهری"

def test_list_projects():
    response = client.get("/projects")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_project():
    response = client.post("/projects", json={
        "title": "پل شهری",
        "location": "گرگان",
        "start_date": "2024-01-01",
        "budget": 1200000
    })
    project_id = response.json()["id"]
    response = client.get(f"/projects/{project_id}")
    assert response.status_code == 200
    assert response.json()["id"] == project_id


def test_update_project():
    response = client.post("/projects", json={
        "title": "پل شهری",
        "location": "گرگان",
        "start_date": "2024-01-01",
        "budget": 1200000
    })
    project_id = response.json()["id"]
    # create a new one to compare it 
    response = client.put(f"/projects/{project_id}", json={
        "title": "پل شهری - به روز شده",
        "location": "گرگان",
        "start_date": "2024-01-01",
        "budget": 1500000
    })
    assert response.status_code == 200
    assert response.json()["title"] == "پل شهری - به روز شده"  
    assert response.json()["budget"] == 1500000 

def test_delete_project():
    response = client.post("/projects", json={
        "title": "پل شهری",
        "location": "گرگان",
        "start_date": "2024-01-01",
        "budget": 1200000
    })
    project_id = response.json()["id"]
    response = client.delete(f"/projects/{project_id}")
    assert response.status_code == 200
    assert response.json()["message"] == "Deleted successfully"


