
from unittest.mock import Mock

from llm.openai_provider import OpenAIProvider


def test_openai_provider_sends_structured_messages():
    provider = OpenAIProvider(
        api_key="test-api-key",
        model="gpt-4.1-mini",
    )

    mock_response = Mock()
    mock_response.output_text = "Generated test response"

    provider.client.responses.create = Mock(return_value=mock_response)

    response = provider.generate_response(
        system_prompt="You are an enterprise AI assistant.",
        user_prompt="Explain RAG.",
    )

    provider.client.responses.create.assert_called_once_with(
        model="gpt-4.1-mini",
        instructions="You are an enterprise AI assistant.",
        input="Explain RAG.",
    )

    assert response == "Generated test response"
