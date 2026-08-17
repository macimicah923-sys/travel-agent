import pytest
from pydantic import ValidationError

from travel_agent.schemas.travel import TravelRequest


def test_rejects_zero_travelers() -> None:
    with pytest.raises(ValidationError):
        TravelRequest(
            origin="湛江",
            destination="广州",
            start_date="2026-09-01",
            end_date="2026-09-05",
            travelers=0,
            budget_cny=10,
            interests=["12", "12"],
        )


def test_accepts_valid_travel_request() -> None:
    request = TravelRequest(
        origin="湛江",
        destination="广州",
        start_date="2026-09-01",
        end_date="2026-09-05",
        travelers=2,
        budget_cny=3000,
        interests=["美食", "历史"],
    )
    assert request.origin == "湛江"
    assert request.travelers == 2
    assert request.interests == ["美食", "历史"]


def test_rejects_end_date_before_start_date() -> None:
    with pytest.raises(ValidationError, match="结束日期不能早于开始日期"):
        TravelRequest(
            origin="湛江",
            destination="广州",
            start_date="2026-09-10",
            end_date="2026-09-05",
            travelers=2,
            budget_cny=3000,
        )
