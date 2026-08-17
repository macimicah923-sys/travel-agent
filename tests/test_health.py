from fastapi.testclient import TestClient

from travel_agent.main import app

client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "app": "Travel Agent", "environment": "development"}
