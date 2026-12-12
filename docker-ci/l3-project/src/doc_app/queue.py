"""Redis-backed job queue shared by the API (producer) and the worker (consumer)."""

from __future__ import annotations

from typing import Protocol

from doc_app.models import IngestJob


class JobQueue(Protocol):
    """Producer/consumer port, so tests can use an in-memory fake instead of Redis."""

    async def enqueue(self, job: IngestJob) -> None:
        """Push the job. Raises `QueueUnavailable` if Redis cannot be reached."""
        ...

    async def dequeue(self, timeout_seconds: float) -> IngestJob | None:
        """Block up to `timeout_seconds` for a job; `None` on timeout (lets the worker check for
        shutdown). A job must not be lost if the worker dies mid-processing (decide: reliable
        queue pattern or accept at-least-once and document it)."""
        ...

    async def dead_letter(self, job: IngestJob) -> None:
        """Park a job that ran out of retries on the dead-letter list."""
        ...

    async def ping(self) -> bool:
        """`True` if the queue backend answers; never raises."""
        ...


class QueueUnavailable(Exception):
    """Redis is down or timed out."""


class InMemoryQueue:
    """Test double, already working: a list-backed `JobQueue`."""

    def __init__(self) -> None:
        self.jobs: list[IngestJob] = []
        self.dead: list[IngestJob] = []
        self.available = True

    async def enqueue(self, job: IngestJob) -> None:
        if not self.available:
            raise QueueUnavailable
        self.jobs.append(job)

    async def dequeue(self, timeout_seconds: float) -> IngestJob | None:
        return self.jobs.pop(0) if self.jobs else None

    async def dead_letter(self, job: IngestJob) -> None:
        if not self.available:
            raise QueueUnavailable
        self.dead.append(job)

    async def ping(self) -> bool:
        return self.available


class RedisQueue:
    """`JobQueue` over a Redis list (`redis.asyncio`)."""

    def __init__(self, url: str, name: str) -> None:
        raise NotImplementedError

    async def enqueue(self, job: IngestJob) -> None:
        raise NotImplementedError

    async def dequeue(self, timeout_seconds: float) -> IngestJob | None:
        raise NotImplementedError

    async def dead_letter(self, job: IngestJob) -> None:
        raise NotImplementedError

    async def ping(self) -> bool:
        raise NotImplementedError
