import pytest

from llm.factory import get_llm_provider
from llm.openai_provider import OpenAIProvider
from llm.ollama_provider import OllamaProvider
from settings import settings


def test_factory_returns_openai_provider(monkeypatch):
    monkeypatch.setattr(settings, "llm_provider", "openai")
    monkeypatch.setattr(settings, "openai_api_key", "test-api-key")

    provider = get_llm_provider()

    assert isinstance(provider, OpenAIProvider)


def test_factory_returns_ollama_provider(monkeypatch):
    monkeypatch.setattr(settings, "llm_provider", "ollama")

    provider = get_llm_provider()

    assert isinstance(provider, OllamaProvider)


def test_factory_requires_openai_api_key(monkeypatch):
    monkeypatch.setattr(settings, "llm_provider", "openai")
    monkeypatch.setattr(settings, "openai_api_key", "")

    with pytest.raises(ValueError, match="OPENAI_API_KEY is required"):
        get_llm_provider()


def test_factory_rejects_unknown_provider(monkeypatch):
    monkeypatch.setattr(settings, "llm_provider", "unknown")

    with pytest.raises(ValueError, match="Unsupported LLM provider"):
        get_llm_provider()
