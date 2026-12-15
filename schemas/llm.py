from pydantic import BaseModel, Field, field_validator


class LLMRequest(BaseModel):
    prompt: str = Field(
        ...,
        min_length=1,
        description="Prompt sent to the language model",
        examples=["Explain what Retrieval-Augmented Generation is."],
    )

    @field_validator("prompt")
    @classmethod
    def validate_prompt(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Prompt cannot be empty or whitespace")

        return value


class LLMResponse(BaseModel):
    response: str = Field(
        ...,
        description="Generated response from the language model",
    )