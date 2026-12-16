
from unittest.mock import Mock

from llm.ollama_provider import OllamaProvider


def test_ollama_provider_sends_structured_messages():
    provider = OllamaProvider(
        base_url="http://localhost:11434",
        model="llama3.2",
    )

    mock_response = Mock()
    mock_response.choices = [
    Mock(message=Mock(content="Generated test response"))
]

    provider.client.chat.completions.create = Mock(
        return_value=mock_response
    )

    response = provider.generate_response(
        system_prompt="You are an enterprise AI assistant.",
        user_prompt="Explain RAG.",
    )

    provider.client.chat.completions.create.assert_called_once_with(
        model="llama3.2",
        messages=[
            {
                "role": "system",
                "content": "You are an enterprise AI assistant.",
            },
            {
                "role": "user",
                "content": "Explain RAG.",
            },
        ],
    )

    assert response == "Generated test response"
