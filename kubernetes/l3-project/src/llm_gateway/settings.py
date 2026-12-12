"""Configuration: environment variables only. In the cluster they come from the ConfigMap
(settings) and the Secret (provider key), never from the image or git."""

from __future__ import annotations

from typing import Literal

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration. Field names map to upper-case env vars (`ANTHROPIC_API_KEY`).

    Contract: `llm_provider` is `"anthropic"` (the real API) or `"fake"` (the `ScriptedStreamer`
    that load tests and rollouts use). `anthropic_api_key` is required only for `"anthropic"`: with
    that provider a missing key fails at startup with a `ValidationError` (add the validator), with
    `"fake"` no key is needed. It is a `SecretStr`, so it never appears in `repr`, logs or probe
    responses.
    """

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    llm_provider: Literal["anthropic", "fake"] = "anthropic"
    anthropic_api_key: SecretStr | None = None
    fake_tokens: int = 600
    """`fake` provider: tokens per stream (with the delay below, a stream of 60 s or longer)."""
    fake_token_delay_seconds: float = 0.1
    llm_model: str = "claude-opus-5-5"
    llm_effort: Literal["low", "medium", "high", "xhigh", "max"] = "medium"
    llm_timeout_seconds: float = 120.0
    max_stream_seconds: float = 300.0
    """Longest a stream may run. `terminationGracePeriodSeconds` must exceed this plus preStop."""
    shutdown_drain_seconds: float = 330.0
    """How long SIGTERM handling waits for active streams before giving up."""
    config_path: str = "/etc/gateway/gateway.json"
    """File mounted from the ConfigMap; readiness requires it to be loaded."""
    port: int = 8000


def get_settings() -> Settings:
    """Return the process-wide settings, built once and cached.

    Raises:
        pydantic.ValidationError: a required variable is missing or malformed.
    """
    raise NotImplementedError
