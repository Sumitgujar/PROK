import os
import secrets
from pydantic import Field, field_validator
from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    mongodb_url: str = "mongodb://127.0.0.1:28017"
    database_name: str = "prok_dev"
    secret_key: str = Field(default_factory=lambda: secrets.token_urlsafe(48))
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    upload_dir: str = "uploads"
    max_file_size: int = 10485760

    ai_provider_url: str = ""
    ai_provider_api_key: str = ""
    ai_model: str = ""
    local_ai_url: str = ""
    local_ai_model: str = ""
    ai_timeout_seconds: int = 15

    cors_origins: list[str] = []

    @field_validator("secret_key")
    @classmethod
    def nonempty_key(cls, value: str) -> str:
        return value or secrets.token_urlsafe(48)

    model_config = SettingsConfigDict(env_file=os.getenv("PROK_ENV_FILE", ".env") or None)


@lru_cache()
def get_settings():
    return Settings()


settings = get_settings()
