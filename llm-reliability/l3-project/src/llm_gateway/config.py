"""Gateway configuration: timeouts, retries and the fallback chain, without code changes."""

from __future__ import annotations

from pydantic import BaseModel, Field


class Timeouts(BaseModel):
    connect: float = 5.0  # seconds
    read: float = 60.0  # seconds; for a stream, the max gap between chunks
    total: float = 120.0  # seconds for one attempt


class RetryPolicy(BaseModel):
    max_retries: int = Field(default=3, ge=0)  # extra attempts per provider
    backoff_base: float = 0.5  # seconds; delay = base * 2**attempt + jitter
    backoff_max: float = 20.0
    honour_retry_after: bool = True


class ProviderRoute(BaseModel):
    provider: str  # key in the `providers` mapping given to `Gateway`
    model: str


class GatewayConfig(BaseModel):
    """Load it from JSON/TOML/env as you like; `routes[0]` is primary, the rest are fallbacks."""

    routes: list[ProviderRoute] = Field(min_length=1)
    timeouts: Timeouts = Timeouts()
    retry: RetryPolicy = RetryPolicy()
