from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import model_validator


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )

    app_name: str = "Enterprise Data API"
    environment: str = "development"
    api_key: str = ""

    # LLM configuration
    llm_provider: str = "openai"
    llm_model: str = "gpt-4.1-mini"
    openai_api_key: str = ""
    ollama_base_url: str = "http://localhost:11434"

    @model_validator(mode="after")
    def validate_production_settings(self):
        if self.environment.lower() == "production" and not self.api_key.strip():
            raise ValueError("API_KEY is required in production")

        return self


settings = Settings()