from fastapi import FastAPI
from pydantic import BaseModel

from travel_agent.config import get_settings
from travel_agent.schemas.travel import TravelPlanPreview, TravelRequest
from travel_agent.services.planner import build_plan_preview


class HealthResponse(BaseModel):
    status: str
    app: str
    environment: str


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(
        title=settings.app_name,
        debug=settings.app_debug,
    )

    @app.get("/health", response_model=HealthResponse)
    def health() -> HealthResponse:
        return HealthResponse(status="ok", app=settings.app_name, environment=settings.app_env)

    @app.post(
        "/travel_requests/validate",
        response_model=TravelRequest,
    )
    def validate_travel_request(request: TravelRequest) -> TravelRequest:
        return request

    @app.post(
        "/travel-plans/preview",
        response_model=TravelPlanPreview,
    )
    def travel_plan_preview(request: TravelRequest) -> TravelPlanPreview:
        return build_plan_preview(request)

    return app


app = create_app()
