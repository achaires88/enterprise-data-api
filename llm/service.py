from llm.factory import get_llm_provider
from llm.prompts.templates import build_prompt


class LLMService:
    """
    Application service responsible for generating LLM responses.
    """

    def __init__(self):
        self.provider = get_llm_provider()

    def generate_response(self, prompt: str) -> str:
        if not prompt.strip():
            raise ValueError("Prompt cannot be empty")

        formatted_prompt = build_prompt(
            user_input=prompt,
        )

        return self.provider.generate_response(formatted_prompt)