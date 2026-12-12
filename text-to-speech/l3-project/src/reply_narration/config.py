"""Settings from `NARRATION_*` environment variables."""

from __future__ import annotations

from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Service configuration. Switching the provider is a config change, not a code change."""

    model_config = SettingsConfigDict(env_prefix="NARRATION_", env_file=".env")

    primary_provider: Literal["api", "local"] = "api"
    fallback_provider: Literal["api", "local"] | None = "local"
    api_base_url: str = "https://tts.example.invalid"
    api_key: str = ""
    # The provider's TTS model id (e.g. OpenAI `model`, ElevenLabs/Cartesia `model_id`).
    api_model: str = ""
    local_model_path: str = ""
    default_voice: str = "default"
    cache_max_entries: int = 256
    provider_timeout_s: float = 10.0
