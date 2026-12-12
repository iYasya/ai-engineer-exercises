"""Client configuration: an app moves to the endpoint by changing only these values."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from openai import AsyncOpenAI


@dataclass(frozen=True)
class EndpointSettings:
    base_url: str  # e.g. the reverse proxy URL ending in /v1
    api_key: str
    model: str
    timeout_s: float = 60.0


def settings_from_env(env: Mapping[str, str]) -> EndpointSettings:
    """Read `LLM_BASE_URL`, `LLM_API_KEY`, `LLM_MODEL` and optional `LLM_TIMEOUT_S`.

    Raises `KeyError` naming the first missing required variable; `ValueError` when
    `LLM_TIMEOUT_S` is not a positive number. Never reads `os.environ` itself."""
    raise NotImplementedError


def build_client(settings: EndpointSettings) -> AsyncOpenAI:
    """An `AsyncOpenAI` pointed at `settings.base_url`. No other code path may differ between
    this endpoint and a hosted provider: only `base_url`, `api_key` and the model name."""
    raise NotImplementedError
