import pytest

from llm.service import LLMService


class FakeLLMProvider:
    def generate_response(self, prompt: str) -> str:
        return f"Generated response for: {prompt}"


def test_service_generates_response(monkeypatch):
    monkeypatch.setattr(
        "llm.service.get_llm_provider",
        lambda: FakeLLMProvider(),
    )

    service = LLMService()

    response = service.generate_response("Hello AI")

    assert response == "Generated response for: Hello AI"


def test_service_rejects_empty_prompt(monkeypatch):
    monkeypatch.setattr(
        "llm.service.get_llm_provider",
        lambda: FakeLLMProvider(),
    )

    service = LLMService()

    with pytest.raises(ValueError, match="Prompt cannot be empty"):
        service.generate_response("")


def test_service_rejects_whitespace_prompt(monkeypatch):
    monkeypatch.setattr(
        "llm.service.get_llm_provider",
        lambda: FakeLLMProvider(),
    )

    service = LLMService()

    with pytest.raises(ValueError, match="Prompt cannot be empty"):
        service.generate_response("   ")