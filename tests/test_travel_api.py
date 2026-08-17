from fastapi.testclient import TestClient

from travel_agent.main import app


def test_travel_api():
    client = TestClient(app)
    response = client.post(
        "/travel_requests/validate",
        json={
            "origin": "湛江",
            "destination": "广州",
            "start_date": "2026-09-01",
            "end_date": "2026-09-05",
            "travelers": 2,
            "budget_cny": 3000,
            "interests": ["美食", "历史"],
        },
    )
    assert response.status_code == 200
    assert response.json()["destination"] == "广州"


def test_travel_api_fail():
    client = TestClient(app)
    response = client.post(
        "/travel_requests/validate",
        json={
            "origin": "湛江",
            "destination": "广州",
            "start_date": "2026-09-01",
            "end_date": "2026-09-05",
            "travelers": 0,
            "budget_cny": 3000,
            "interests": ["美食", "历史"],
        },
    )
    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "travelers"]


def test_creates_travel_plan_preview() -> None:
    client = TestClient(app)
    response = client.post(
        "/travel-plans/preview",
        json={
            "origin": "湛江",
            "destination": "广州",
            "start_date": "2026-09-01",
            "end_date": "2026-09-05",
            "travelers": 2,
            "budget_cny": 3000,
        },
    )
    assert response.status_code == 200

    data = response.json()
    assert data["trip_days"] == 5
    assert data["budget_per_person_cny"] == 1500.0
    assert data["destination"] == "广州"
