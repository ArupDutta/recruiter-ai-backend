from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

from typing import Literal


class Settings(BaseSettings):
    """Application configuration loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )

    # -------------------------------------------------
    # Application
    # -------------------------------------------------

    APP_NAME: str = Field(default="Recruiter AI Backend")
    APP_VERSION: str = Field(default="0.1.0")
    APP_ENV: Literal["development", "production", "testing"] = Field(
    default="development")
    DEBUG: bool = Field(default=True)

    HOST: str = Field(default="0.0.0.0")
    PORT: int = Field(default=8000)

    # -------------------------------------------------
    # Logging
    # -------------------------------------------------

    LOG_LEVEL: str = Field(default="INFO")

    # -------------------------------------------------
    # OpenAI
    # -------------------------------------------------

    OPENAI_API_KEY: str = Field(default="")

    # -------------------------------------------------
    # Database
    # -------------------------------------------------

    DATABASE_URL: str = Field(default="")

    # -------------------------------------------------
    # Storage
    # -------------------------------------------------

    UPLOAD_DIR: str = Field(default="uploads")
    STORAGE_DIR: str = Field(default="storage")


@lru_cache
def get_settings() -> Settings:
    """
    Return a cached Settings instance.

    The configuration is loaded only once during the application's lifetime.
    """
    return Settings()


settings = get_settings()