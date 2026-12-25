"""
Concepts covered: Pydantic Settings, environment variables, configuration management
"""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """App configuration loaded from environment variables"""
    llm_api_key: str = "your-api-key-here"
    llm_api_url: str = "https://api.openai.com/v1/chat/completions"
    llm_model: str = "gpt-3.5-turbo"

    class Config:
        env_file = ".env"


def get_settings() -> Settings:
    """Dependency: returns settings instance"""
    return Settings()


settings = get_settings()
