
from openai import OpenAI

from llm.provider import LLMProvider


class OpenAIProvider(LLMProvider):
    """
    LLM provider implementation using OpenAI.
    """

    def __init__(self, api_key: str, model: str):
        self.client = OpenAI(api_key=api_key)
        self.model = model

    def generate_response(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> str:
        response = self.client.responses.create(
            model=self.model,
            instructions=system_prompt,
            input=user_prompt,
        )

        return response.output_text
