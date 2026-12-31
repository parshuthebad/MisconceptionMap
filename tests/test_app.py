from fastapi.testclient import TestClient

from app import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_homepage_serves_checked_in_frontend():
    response = client.get("/")
    assert response.status_code == 200
    assert "MisconceptionMap" in response.text


def test_rejects_unsupported_upload_type():
    response = client.post(
        "/api/analyze",
        files={"image": ("notes.txt", b"not an image", "text/plain")},
    )
    assert response.status_code == 415
