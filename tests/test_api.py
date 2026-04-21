import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.core.database import Base, get_db

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


@pytest.fixture(scope="function")
def test_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client(test_db):
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_root_endpoint(client):
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "service" in data
    assert data["status"] == "operational"


def test_create_review(client):
    payload = {
        "title": "Test Code Review",
        "review_type": "code_review",
        "description": "Reviewing authentication module"
    }
    response = client.post("/api/reviews/", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Code Review"
    assert data["status"] == "pending"


def test_list_reviews(client):
    response = client.get("/api/reviews/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_review_not_found(client):
    response = client.get("/api/reviews/999")
    assert response.status_code == 404


def test_analyze_code(client):
    payload = {
        "code": "def hello(): return 'world'",
        "context": "Simple test function"
    }
    response = client.post("/api/ai/analyze-code", json=payload)
    assert response.status_code == 200
    assert "analysis" in response.json()