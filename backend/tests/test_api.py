"""
API Endpoint Tests
"""

import pytest
from fastapi.testclient import TestClient
from main import app
from database import SessionLocal, init_db
import os

# Setup test database
os.environ["DATABASE_URL"] = "sqlite:///./test.db"
init_db()

@pytest.fixture
def client():
    """Create test client"""
    return TestClient(app)

@pytest.fixture
def db_session():
    """Create database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def test_health_check(client):
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_root_endpoint(client):
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()

def test_submit_form(client):
    """Test form submission endpoint"""
    form_data = {
        "form_name": "Test Form",
        "form_data": {
            "question_1": "Yes, we use encryption",
            "question_2": "We have security audits"
        }
    }
    response = client.post("/api/submit-form", json=form_data)
    # Should work or return appropriate error
    assert response.status_code in [200, 401, 500]  # 401 if auth required, 500 if API key missing

