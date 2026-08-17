from travel_agent.agents.tools.budget_tools import calculate_travel_budget


def test_calculates_travel_budget() -> None:
    result = calculate_travel_budget.invoke(
        {
            "total_budget_cny": 2000,
            "travelers": 2,
            "trip_days": 5,
        }
    )
    assert result["budget_per_person_cny"] == 1000.0
    assert result["daily_budget_per_person_cny"] == 200.0
