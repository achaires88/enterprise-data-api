
from abc import ABC, abstractmethod


class LLMProvider(ABC):
    """
    Base interface for all LLM providers.
    """

    @abstractmethod
    def generate_response(self, prompt: str) -> str:
        """
        Generate a response from the language model.

        Args:
            prompt: User input.

        Returns:
            Model-generated response.
        """
        pass
