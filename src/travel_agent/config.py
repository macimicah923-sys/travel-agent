from functools import lru_cache
from typing import Literal

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables or a local .env file."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "Travel Agent"
    app_env: Literal["development", "test", "production"] = "development"
    app_debug: bool = False
    database_url: str = "sqlite+aiosqlite:///./data/travel_agent.db"

    model_provider: str = "mock"
    model_name: str = "mock-travel-planner"
    model_api_key: SecretStr | None = None
    model_base_url: str | None = None


@lru_cache
def get_settings() -> Settings:
    return Settings()
