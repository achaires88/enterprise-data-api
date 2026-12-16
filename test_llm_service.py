import pytest

from llm.service import LLMService


class FakeLLMProvider:
    def generate_response(self, prompt: str) -> str:
        return f"Generated response for: {prompt}"


def test_service_generates_response(monkeypatch):
    class FakeLLMProvider:
        def generate_response(
            self,
            system_prompt: str,
            user_prompt: str,
        ) -> str:
            assert "enterprise AI assistant" in system_prompt
            assert "Do not invent facts or business data" in system_prompt
            assert user_prompt == "Hello AI"

            return "Generated test response"

    monkeypatch.setattr(
        "llm.service.get_llm_provider",
        lambda: FakeLLMProvider(),
    )

    service = LLMService()

    response = service.generate_response("Hello AI")

    assert response == "Generated test response"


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