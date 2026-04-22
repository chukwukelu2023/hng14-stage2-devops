from fastapi.testclient import TestClient
from unittest.mock import MagicMock
from api.main import app, get_redis

client = TestClient(app)

# Fake Redis
mock_redis = MagicMock()

# Override dependency
app.dependency_overrides[get_redis] = lambda: mock_redis


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_job():
    mock_redis.lpush.return_value = None
    mock_redis.hset.return_value = None

    response = client.post("/jobs")
    assert response.status_code == 200
    assert "job_id" in response.json()


def test_get_job_found():
    mock_redis.hget.return_value = "queued"

    response = client.get("/jobs/test-id")
    assert response.status_code == 200
    assert response.json()["status"] == "queued"
