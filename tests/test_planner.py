from travel_agent.schemas.travel import TravelRequest
from travel_agent.services.planner import build_plan_preview


def test_build_plan_preview() -> None:
    request = TravelRequest(
        origin="湛江",
        destination="广州",
        start_date="2026-09-01",
        end_date="2026-09-05",
        travelers=2,
        budget_cny=3000,
    )

    preview = build_plan_preview(request)

    assert preview.trip_days == 5
    assert preview.budget_per_person_cny == 1500.0
