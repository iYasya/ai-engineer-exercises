"""Trace context through a job queue: `traceparent` in the message, extracted in the worker."""

from __future__ import annotations

from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field
from typing import Protocol

from opentelemetry.trace import Tracer

from llm_obs.models import LlmRequest


@dataclass(frozen=True, slots=True)
class Job:
    request: LlmRequest
    # Carrier for W3C trace context: `traceparent` (and `tracestate` when present).
    headers: dict[str, str] = field(default_factory=dict)


class JobQueue(Protocol):
    name: str  # the destination name used in span names (`{name} publish` / `{name} process`)

    async def put(self, job: Job) -> None: ...

    async def get(self) -> Job: ...


class InMemoryQueue:
    """Working `asyncio.Queue` wrapper (test infrastructure); real brokers sit behind `JobQueue`."""

    def __init__(self, name: str = "llm-jobs") -> None:
        import asyncio

        self.name = name
        self._queue: asyncio.Queue[Job] = asyncio.Queue()

    async def put(self, job: Job) -> None:
        await self._queue.put(job)

    async def get(self) -> Job:
        return await self._queue.get()


async def enqueue(queue: JobQueue, request: LlmRequest, *, tracer: Tracer) -> None:
    """Put a job on the queue with the *current* context injected into `Job.headers`.

    Open a span `{queue.name} publish` (kind PRODUCER) as a child of the current span and inject
    its context, so the worker's span becomes a child of the publish span. Without an active
    parent span the publish span is the root of a new trace (its traceparent is still injected);
    with a non-recording tracer (e.g. `NoOpTracer`) nothing is injected and the headers stay empty.
    """
    raise NotImplementedError


async def run_worker_once(
    queue: JobQueue,
    handle: Callable[[LlmRequest], Awaitable[object]],
    *,
    tracer: Tracer,
) -> None:
    """Take one job, extract its context and run `handle` inside a CONSUMER span
    `{queue.name} process` that is a child of the producer's span, so the LLM span lands in the
    HTTP request's trace. A job with missing or malformed headers starts a new trace instead of
    failing.
    """
    raise NotImplementedError
