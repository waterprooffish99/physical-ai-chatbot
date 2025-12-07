from fastapi.testclient import TestClient
from ..src.main import app
from ..src.database import SessionLocal, engine
from ..src import models

client = TestClient(app)

def setup_module(module):
    models.Base.metadata.create_all(bind=engine)

def teardown_module(module):
    models.Base.metadata.drop_all(bind=engine)

def test_create_user():
    response = client.post(
        "/api/users/",
        json={"email": "test@example.com"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == "test@example.com"
    assert "id" in data
    assert "created_at" in data

def test_create_user_existing_email():
    response = client.post(
        "/api/users/",
        json={"email": "test@example.com"},
    )
    assert response.status_code == 400
    assert response.json() == {"detail": "Email already registered"}
