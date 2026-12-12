"""A thin Anthropic-backed `ExtractionFeature` (your stand-in for the real Document Extractor)."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from anthropic import AsyncAnthropic

from cost_latency.models import ExtractionRequest, ExtractionResult


class AnthropicExtractionFeature:
    """Implements `ExtractionFeature` over `client.messages.create`.

    The system prompt is sent as blocks so the static `request.instructions` can carry a
    `cache_control` breakpoint (see `caching.build_system_blocks`); `request.document` goes in the
    user message. Parses the reply text with `parse` (text -> dict, e.g. `json.loads`; it raises
    on bad input) and raises `ValidationFailed` when it cannot, or when `validate` (dict -> error
    message or None) reports a problem; the exception carries the call's model, usage and
    latency. Measures `latency_s` with an injectable clock and maps `response.usage` to
    `TokenUsage` (including the cache fields).

    Both default models (Haiku 5.5, Opus 5.5) think adaptively and thinking counts toward
    `max_tokens`, so the default is 16000; `effort` goes into `output_config={"effort": ...}`
    and no `temperature` is sent (both models reject non-default values).
    """

    def __init__(
        self,
        client: AsyncAnthropic,
        *,
        parse: Callable[[str], dict[str, Any]],
        validate: Callable[[dict[str, Any]], str | None],
        max_tokens: int = 16000,
        effort: str = "low",
        clock: Callable[[], float] | None = None,
    ) -> None:
        raise NotImplementedError

    async def extract(self, request: ExtractionRequest, *, model: str) -> ExtractionResult:
        raise NotImplementedError
