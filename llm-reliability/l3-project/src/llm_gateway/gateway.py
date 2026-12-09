"""The gateway. Implement `complete` and `stream`."""

from __future__ import annotations

import asyncio
from collections.abc import AsyncIterator, Awaitable, Callable, Mapping

from llm_gateway.config import GatewayConfig
from llm_gateway.models import ChatRequest, ChatResponse, StreamChunk
from llm_gateway.providers.base import Provider
from llm_gateway.tracing import Tracer


class Gateway:
    def __init__(
        self,
        config: GatewayConfig,
        providers: Mapping[str, Provider],
        tracer: Tracer,
        *,
        sleep: Callable[[float], Awaitable[None]] = asyncio.sleep,
    ) -> None:
        """`sleep` is the backoff sleep: tests pass a fake that records delays."""
        self.config = config
        self.providers = providers
        self.tracer = tracer
        self.sleep = sleep

    async def complete(self, request: ChatRequest) -> ChatResponse:
        """Try each route in order. Within a route retry retryable errors with exponential
        backoff + jitter (or `retry_after`, capped by `backoff_max`). `InvalidRequest` is raised
        at once. When every route fails: `AllProvidersFailed`. Exactly one trace per call."""
        raise NotImplementedError

    def stream(self, request: ChatRequest) -> AsyncIterator[StreamChunk]:
        """Same policy as `complete`, but a retry or fallback is allowed only before the first
        chunk reaches the caller; after that a failure is raised as `StreamBroken`."""
        raise NotImplementedError
