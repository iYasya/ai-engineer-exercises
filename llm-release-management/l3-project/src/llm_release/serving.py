"""The LLM feature itself: serve one request with the bundle the rollout picks."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from datetime import datetime
from typing import Protocol

from anthropic import AsyncAnthropic

from llm_release.models import CallRecord, Completion, ModelPrice, ReleaseBundle, Request
from llm_release.registry import CachedRegistryClient
from llm_release.rollout import Rollout
from llm_release.shadow import ShadowRunner


class LLMClient(Protocol):
    """Provider boundary. The real one wraps the Anthropic SDK (`live` tests only)."""

    async def complete(self, bundle: ReleaseBundle, request: Request) -> Completion:
        """Raises on provider errors; never retries."""
        ...


class TraceSink(Protocol):
    def record(self, record: CallRecord) -> None: ...


class AnthropicLLMClient:
    """Renders `bundle.prompt` as the system prompt and calls `client.messages.create` with
    `bundle.params` (`model`, `max_tokens`, `output_config={"effort": ...}`; no `temperature`).
    Reads the text blocks and `usage.input_tokens`/`usage.output_tokens`."""

    def __init__(self, client: AsyncAnthropic) -> None:
        raise NotImplementedError

    async def complete(self, bundle: ReleaseBundle, request: Request) -> Completion:
        raise NotImplementedError


def estimate_cost_usd(
    bundle: ReleaseBundle, completion: Completion, prices: Mapping[str, ModelPrice]
) -> float:
    """Cost of one call from token counts and `prices[bundle.params.model]`. Raises KeyError for
    a model with no price (never guess one)."""
    raise NotImplementedError


class FeatureService:
    """`handle` picks a bundle for the user, calls the model, and records a `CallRecord`.

    - The bundle comes from `Rollout.assign(user_id)` (rollout.py); the same user always gets the
      same bundle while the stage does not change.
    - A provider error is recorded (`error` set) and re-raised; the trace is written either way.
    - If a `ShadowRunner` is configured it is triggered after the primary call is dispatched and
      must never delay or fail the primary reply.
    - Every record carries `bundle_id`.
    - The service process keeps `rollout` in sync with the state file through `Rollout.reload`
      (a poll loop owned by whoever runs the service), so CLI changes apply without a deploy.
    """

    def __init__(
        self,
        *,
        rollout: Rollout,
        registry: CachedRegistryClient,
        client: LLMClient,
        sink: TraceSink,
        prices: Mapping[str, ModelPrice],
        now: Callable[[], datetime],
        monotonic: Callable[[], float],
        shadow: ShadowRunner | None = None,
    ) -> None:
        """`registry.get_by_id` turns the assigned bundle id into the bundle; `now` stamps
        `started_at`, `monotonic` (seconds) measures `latency_ms`."""
        raise NotImplementedError

    async def handle(self, request: Request) -> Completion:
        raise NotImplementedError
