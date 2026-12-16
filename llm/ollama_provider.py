
from openai import OpenAI

from llm.provider import LLMProvider


class OllamaProvider(LLMProvider):
    """
    LLM provider implementation using a local Ollama server.
    """

    def __init__(self, base_url: str, model: str):
        self.client = OpenAI(
            base_url=f"{base_url.rstrip('/')}/v1",
            api_key="ollama",
        )
        self.model = model

    def generate_response(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )

        return response.choices[0].message.content or ""
