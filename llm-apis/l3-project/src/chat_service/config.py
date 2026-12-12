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
    # Opus 5.5 defaults to "medium"; "low" suits chat. One of low/medium/high/xhigh/max.
    anthropic_effort: Literal["low", "medium", "high", "xhigh", "max"] = "low"
    openai_api_key: SecretStr | None = None
    openai_base_url: str | None = None  # e.g. http://localhost:11434/v1 for Ollama
    openai_model: str = ""  # set CHAT_OPENAI_MODEL to the model you pick
    max_tokens: int = 16000  # Opus 5.5 thinking counts toward max_tokens
    system_prompt: str = "You are a helpful assistant."
    database_url: str = "postgresql+asyncpg://chat:chat@localhost:5432/chat"
