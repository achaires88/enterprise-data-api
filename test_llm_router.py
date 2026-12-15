from fastapi.testclient import TestClient

from main import app
from settings import settings
from rate_limiter import limiter


client = TestClient(app)

HEADERS = {"X-API-Key": settings.api_key}


def test_generate_llm_response(monkeypatch):

    class FakeLLMService:
        def generate_response(self, prompt: str) -> str:
            return f"Test response for: {prompt}"

    monkeypatch.setattr(
        "llm.router.LLMService",
        FakeLLMService,
    )

    response = client.post(
        "/llm/generate",
        json={"prompt": "Hello AI"},
        headers=HEADERS,
    )

    assert response.status_code == 200
    assert response.json() == {
        "response": "Test response for: Hello AI"
    }


def test_generate_llm_response_empty_prompt():

    response = client.post(
        "/llm/generate",
        json={"prompt": ""},
        headers=HEADERS,
    )

    assert response.status_code == 422


def test_generate_llm_response_missing_api_key():

    response = client.post(
        "/llm/generate",
        json={"prompt": "Hello AI"},
    )

    assert response.status_code == 401

def test_generate_llm_response_rate_limit(monkeypatch):
    limiter._storage.reset()
    class FakeLLMService:
        def generate_response(self, prompt: str) -> str:
            return "Test response"

    monkeypatch.setattr(
        "llm.router.LLMService",
        FakeLLMService,
    )

    responses = []

    for _ in range(6):
        response = client.post(
            "/llm/generate",
            json={"prompt": "Hello AI"},
            headers=HEADERS,
        )
        responses.append(response.status_code)

    assert responses.count(200) == 5
    assert responses.count(429) == 1

def test_generate_llm_response_whitespace_prompt():

    response = client.post(
        "/llm/generate",
        json={"prompt": "   "},
        headers=HEADERS,
    )

    assert response.status_code == 422