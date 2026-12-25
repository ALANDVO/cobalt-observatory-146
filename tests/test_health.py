"""Health check endpoint tests for cobalt-observatory-146."""

from fastapi.testclient import TestClient
from src.api.app import app


def test_health_ok():
    """GET /api/health returns 200 with expected JSON."""
    with TestClient(app) as client:
        response = client.get("/api/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert data["version"] == "0.1.0"
