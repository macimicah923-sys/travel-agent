from travel_agent.schemas.travel import TravelPlanPreview, TravelRequest


def build_plan_preview(request: TravelRequest) -> TravelPlanPreview:
    trip_days = (request.end_date - request.start_date).days + 1
    budget_per_person = request.budget_cny / request.travelers
    return TravelPlanPreview(
        origin=request.origin,
        destination=request.destination,
        trip_days=trip_days,
        travelers=request.travelers,
        total_budget_cny=request.budget_cny,
        budget_per_person_cny=budget_per_person,
    )
