from abc import ABC, abstractmethod


class LLMProvider(ABC):
    """
    Base interface for all LLM providers.
    """

    @abstractmethod
    def generate_response(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> str:
        """
        Generate a response from the language model.

        Args:
            system_prompt: Instructions defining the assistant's behavior.
            user_prompt: User's request.

        Returns:
            Model-generated response.
        """
        pass