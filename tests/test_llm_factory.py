import pytest
from langchain_openai import ChatOpenAI

from travel_agent.config import Settings
from travel_agent.llm.factory import create_chat_model


def test_create_dashscope_chat_model() -> None:
    settings = Settings(
        _env_file=None,
        model_provider="dashscope",
        model_name="test-model",
        model_api_key="test-key",
        model_base_url="https://example.com/compatible-mode/v1",
    )

    model = create_chat_model(settings)

    assert isinstance(model, ChatOpenAI)
    assert model.model_name == "test-model"


def test_rejects_missing_model_api_key() -> None:
    settings = Settings(
        _env_file=None,
        model_provider="dashscope",
        model_name="test-model",
        model_api_key=None,
        model_base_url="https://example.com/compatible-mode/v1",
    )

    with pytest.raises(ValueError, match="MODEL_API_KEY"):
        create_chat_model(settings)
