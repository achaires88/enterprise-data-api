from llm.openai_provider import OpenAIProvider
from llm.ollama_provider import OllamaProvider
from settings import settings


def get_llm_provider():
    provider = settings.llm_provider.lower()

    if provider == "openai":
        if not settings.openai_api_key.strip():
            raise ValueError(
                "OPENAI_API_KEY is required when using OpenAI"
            )

        return OpenAIProvider(
            api_key=settings.openai_api_key,
            model=settings.llm_model,
        )

    if provider == "ollama":
        return OllamaProvider(
            base_url=settings.ollama_base_url,
            model=settings.llm_model,
        )

    raise ValueError(
        f"Unsupported LLM provider: {provider}"
    )