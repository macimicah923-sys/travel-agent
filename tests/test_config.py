from travel_agent.config import Settings


def test_settings_have_safe_local_defaults() -> None:
    settings = Settings(_env_file=None)

    assert settings.app_env == "development"
    assert settings.model_provider == "mock"
    assert settings.model_api_key is None


def test_settings_read_environment(monkeypatch) -> None:
    monkeypatch.setenv("APP_ENV", "test")
    monkeypatch.setenv("APP_DEBUG", "true")
    monkeypatch.setenv("MODEL_NAME", "test-model")
    monkeypatch.setenv(
        "MODEL_BASE_URL",
        "https://example.com/compatible-mode/v1",
    )

    settings = Settings(_env_file=None)
    assert settings.model_base_url == "https://example.com/compatible-mode/v1"
    assert settings.app_env == "test"
    assert settings.app_debug is True
    assert settings.model_name == "test-model"
