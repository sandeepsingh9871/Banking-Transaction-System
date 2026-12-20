from fastapi.testclient import TestClient

from app.main import app


def test_login_returns_bearer_token():
    response = TestClient(app).post(
        "/api/v1/auth/login",
        json={"email": "customer@example.com", "password": "test-password"},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["token_type"] == "bearer"
    assert body["access_token"]
