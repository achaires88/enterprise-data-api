from llm.factory import get_llm_provider
from llm.prompts.templates import SYSTEM_PROMPT


class LLMService:
    """
    Application service responsible for generating LLM responses.
    """

    def __init__(self):
        self.provider = get_llm_provider()

    def generate_response(self, prompt: str) -> str:
        if not prompt.strip():
            raise ValueError("Prompt cannot be empty")

        return self.provider.generate_response(
            system_prompt=SYSTEM_PROMPT,
            user_prompt=prompt,
        )