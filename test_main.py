import pytest
from fastapi.testclient import TestClient
from main import app

@pytest.fixture
def client():
    return TestClient(app)

@pytest.fixture
def post_sample_data():
    return{

        "id": 1,
        "name": "Aditya",
        "age": 21, 
        "course": "AI", 
        "email": "test1@gmail.com"
    }

def test1_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the Student Management API"}

def test2_students(client, post_sample_data):
    
    response = client.post("/students", json = post_sample_data)
    assert response.status_code == 200
    # assert response.json()["status"] == "added"
    # assert response.json["students"]["id"] == 2
    assert response.json()["name"] == "Aditya"
    assert response.json()["age"] == 21
      # assert response.json()["student"]["course"] == "ML"
    assert response.json()["email"] == "test1@gmail.com"

def test3_get_students(client, post_sample_data):
    # post the data (add the first student)
    client.post("/students", json = post_sample_data)

    # get the data
    response = client.get("/students")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) >= 1

def test4_get_ID(client, post_sample_data):
    client.post("/students", json = post_sample_data)

    response = client.get("/students")
    assert response.status_code == 200
    data = response.json()
    assert data[0]["name"] == "Aditya"