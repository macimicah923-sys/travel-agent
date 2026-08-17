from langchain_core.tools import tool


@tool()
def calculate_travel_budget(
    total_budget_cny: int,
    travelers: int,
    trip_days: int,
) -> dict[str, float]:
    """计算旅行的人均总预算和每人每天预算"""

    if total_budget_cny <= 0 or travelers <= 0 or trip_days <= 0:
        raise ValueError("三个参数必须大于0")

    budget_per_person = total_budget_cny / travelers
    daily_budget = total_budget_cny / trip_days / travelers

    return {
        "total_budget_cny": float(total_budget_cny),
        "budget_per_person_cny": budget_per_person,
        "daily_budget_per_person_cny": daily_budget,
    }
