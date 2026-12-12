"""The call to a provider deployment. A Protocol so tests inject faults deterministically."""

from __future__ import annotations

from collections.abc import AsyncIterator, Mapping
from typing import Protocol

import httpx2

from team_gateway.models import ChatCompletionChunk, ChatCompletionRequest, ChatCompletionResponse
from team_gateway.routing import Deployment


class UpstreamError(Exception):
    """A deployment failed. `retryable` is True for 429/5xx/timeout/connection errors.

    Non-retryable errors (400, 401 from the provider) are the caller's or our config's fault and
    must not be retried on another deployment nor count toward its cooldown.
    """

    def __init__(self, message: str, *, status: int | None, retryable: bool) -> None:
        super().__init__(message)
        self.status = status
        self.retryable = retryable


class Upstream(Protocol):
    async def complete(
        self, deployment: Deployment, request: ChatCompletionRequest
    ) -> ChatCompletionResponse:
        """Call the deployment with its own `provider_model` and key. Raises `UpstreamError`."""
        ...

    def stream(
        self, deployment: Deployment, request: ChatCompletionRequest
    ) -> AsyncIterator[ChatCompletionChunk]:
        """Stream chunks; the final chunk carries `usage`."""
        ...


class HttpUpstream:
    """`Upstream` over `httpx2.AsyncClient` to an OpenAI-compatible provider. Live-tested only.

    `secrets` maps `Deployment.api_key_ref` to the provider key (built from the gateway's
    environment at startup); a missing ref is a config error, never sent upstream empty.
    Map 429/5xx/timeouts/connection errors to retryable `UpstreamError`, 4xx to non-retryable.
    """

    def __init__(self, client: httpx2.AsyncClient, secrets: Mapping[str, str]) -> None:
        self._client = client
        self._secrets = secrets

    async def complete(
        self, deployment: Deployment, request: ChatCompletionRequest
    ) -> ChatCompletionResponse:
        raise NotImplementedError

    def stream(
        self, deployment: Deployment, request: ChatCompletionRequest
    ) -> AsyncIterator[ChatCompletionChunk]:
        raise NotImplementedError
