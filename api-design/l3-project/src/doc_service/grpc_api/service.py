"""gRPC inference service. Generated code is not committed (see README: `gen/`).

The handler logic works on plain Python types, so it is testable without generated stubs. The thin
servicer that adapts it to `docservice.inference.v1` messages is imported lazily from `gen/`.
"""

from __future__ import annotations

from collections.abc import AsyncIterator, Awaitable, Callable
from dataclasses import dataclass
from typing import Any

import grpc

from doc_service.llm import LlmClient
from doc_service.models import Document
from doc_service.store import Store


@dataclass(frozen=True, slots=True)
class CallContext:
    """What the handler needs from `grpc.aio.ServicerContext`: the remaining time and metadata."""

    time_remaining: float | None
    metadata: dict[str, str]


def status_for(error: Exception) -> grpc.StatusCode:
    """`NotFoundError` -> NOT_FOUND, `InvalidArgumentError` -> INVALID_ARGUMENT,
    `RateLimitedError` -> RESOURCE_EXHAUSTED, `UnavailableError` -> UNAVAILABLE, anything else
    -> INTERNAL (with a generic message)."""
    raise NotImplementedError


class InferenceHandler:
    def __init__(self, store: Store, llm: LlmClient) -> None:
        self.store = store
        self.llm = llm

    async def get_document(self, document_id: str) -> Document:
        """Unary. Raise `NotFoundError` for an unknown id (the servicer maps it)."""
        raise NotImplementedError

    async def classify(self, document_id: str) -> str:
        """Unary. One `llm.classify` call; `NotFoundError` for an unknown id."""
        raise NotImplementedError

    def summarize(self, document_id: str, ctx: CallContext) -> AsyncIterator[str]:
        """Server streaming: yield one token at a time. Stop the LLM call when the consumer is
        cancelled or `ctx.time_remaining` runs out (cancel the underlying `llm.stream`)."""
        raise NotImplementedError


class AuthLoggingInterceptor:
    """Server interceptor (subclass `grpc.aio.ServerInterceptor` once you wire it): reject calls
    without a valid `authorization` metadata value with UNAUTHENTICATED, and log method, status and
    duration."""

    def __init__(self, valid_tokens: set[str]) -> None:
        self.valid_tokens = valid_tokens

    async def intercept_service(
        self,
        continuation: Callable[[Any], Awaitable[Any]],
        handler_call_details: Any,
    ) -> Any:
        raise NotImplementedError


async def serve(handler: InferenceHandler, address: str = "[::]:50051") -> None:
    """Start a `grpc.aio.server`, register the generated servicer around `handler`, add the
    interceptor and wait for termination."""
    raise NotImplementedError
