"""Configuration from environment variables (prefix `CHAT_`, `.env` supported)."""

from __future__ import annotations

from typing import Literal

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

ProviderName = Literal["anthropic", "openai"]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="CHAT_", env_file=".env", env_ignore_empty=True, extra="ignore"
    )

    provider: ProviderName = "anthropic"
    anthropic_api_key: SecretStr | None = None
    anthropic_model: str = "claude-opus-5-5"
    openai_api_key: SecretStr | None = None
    openai_model: str = ""  # set CHAT_OPENAI_MODEL to the model you pick
    max_tokens: int = 1024
    system_prompt: str = "You are a helpful assistant."
    database_url: str = "postgresql+asyncpg://chat:chat@localhost:5432/chat"
