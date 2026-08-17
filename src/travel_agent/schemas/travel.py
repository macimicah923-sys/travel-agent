from datetime import date
from typing import Self

from pydantic import BaseModel, Field, model_validator


class TravelRequest(BaseModel):
    origin: str = Field(description="The city you are traveling to")
    destination: str = Field(description="The city is your destination")
    start_date: date = Field(description="开始时间")
    end_date: date = Field(description="结束日期")
    travelers: int = Field(ge=1, le=20)
    budget_cny: int = Field(gt=0)
    interests: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_date_range(self) -> Self:
        if self.start_date > self.end_date:
            raise ValueError("结束日期不能早于开始日期")

        return self


class TravelPlanPreview(BaseModel):
    origin: str
    destination: str
    trip_days: int
    travelers: int
    total_budget_cny: int
    budget_per_person_cny: float
