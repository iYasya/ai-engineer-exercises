"""Configuration: environment variables only, no secrets in code or image."""

from __future__ import annotations

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """All runtime configuration. Field names map to upper-case env vars (`DATABASE_URL`).

    Contract: required values (`database_url`, `redis_url`, `anthropic_api_key` and the two LLM
    prices, filled from the provider's pricing page) have no default,
    so a missing one fails at startup with a `ValidationError` naming the field. Secrets are
    `SecretStr` so they never show up in `repr`, logs or health responses. A local `.env` file is
    read for development only; real environments pass variables directly.
    """

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str
    redis_url: str
    anthropic_api_key: SecretStr
    llm_model: str = "claude-opus-5-5"
    llm_input_usd_per_mtok: float
    llm_output_usd_per_mtok: float
    llm_timeout_seconds: float = 30.0
    queue_name: str = "ingest"
    otel_exporter_otlp_endpoint: str | None = None
    log_level: str = "INFO"


def get_settings() -> Settings:
    """Return the process-wide settings, built once and cached.

    Raises:
        pydantic.ValidationError: a required variable is missing or malformed.
    """
    raise NotImplementedError
