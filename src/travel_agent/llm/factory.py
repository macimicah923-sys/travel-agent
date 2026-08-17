from langchain_core.language_models import BaseChatModel
from langchain_openai import ChatOpenAI

from travel_agent.config import Settings, get_settings


def create_chat_model(settings: Settings | None = None) -> BaseChatModel:
    settings = settings or get_settings()

    if settings.model_provider != "dashscope":
        raise ValueError("Unsupported model provider")

    if settings.model_api_key is None:
        raise ValueError("MODEL_API_KEY is required")

    if settings.model_base_url is None:
        raise ValueError("MODEL_BASE_URL is required")

    return ChatOpenAI(
        model=settings.model_name,
        api_key=settings.model_api_key,
        base_url=settings.model_base_url,
    )
