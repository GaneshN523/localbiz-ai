
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_endpoint():
    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_get_businesses():
    response = client.get("/api/v1/businesses/")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) >= 1


def test_get_missing_business():
    response = client.get("/api/v1/businesses/999")

    assert response.status_code == 404

    assert response.json() == {
        "error": "Business not found",
        "status_code": 404,
    }


def test_create_business():
    user_response = client.post(
        "/api/v1/users/",
        json={
            "name": "Test User",
            "email": "testbusiness@example.com",
            "password": "StrongPassword123!",
        },
    )

    assert user_response.status_code == 201

    user_id = user_response.json()["id"]

    payload = {
        "owner_id": user_id,
        "name": "Test Business",
        "city": "Sangli",
        "category": "Retail",
        "description": "Testing business creation.",
    }

    response = client.post(
        "/api/v1/businesses/",
        json=payload,
    )

    assert response.status_code == 201
    assert response.json()["owner_id"] == user_id
    assert response.json()["name"] == "Test Business"


def test_invalid_business():
    payload = {
        "name": "",
        "city": "Sangli",
        "category": "Retail",
    }

    response = client.post(
        "/api/v1/businesses/",
        json=payload,
    )

    assert response.status_code == 422


def test_dashboard():
    response = client.get("/")

    assert response.status_code == 200
    assert "LocalBiz AI" in response.text
