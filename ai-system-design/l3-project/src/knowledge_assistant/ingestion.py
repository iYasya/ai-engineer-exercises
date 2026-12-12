"""Background ingestion: API enqueues, a worker chunks, embeds and writes to the vector store."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum
from typing import Protocol

from knowledge_assistant.tracing import Tracer


class JobStatus(StrEnum):
    QUEUED = "queued"
    RUNNING = "running"
    DONE = "done"
    FAILED = "failed"
    DEAD = "dead"  # retries exhausted, parked in the dead-letter queue


@dataclass(slots=True)
class Job:
    id: str
    tenant_id: str
    document_id: str
    text: str
    attempts: int = 0
    status: JobStatus = JobStatus.QUEUED
    trace: dict[str, str] = field(default_factory=dict)  # from `Tracer.inject`


class JobQueue(Protocol):
    async def put(self, job: Job) -> None:
        """Enqueue a job (a new one, or a FAILED one for a retry). A DEAD job is parked in the
        dead-letter list instead of the pending queue."""
        ...

    async def get(self) -> Job | None:
        """Pop the next job or return None if empty."""
        ...

    async def update(self, job: Job) -> None:
        """Persist `job.status` / `job.attempts` (RUNNING, DONE) without enqueueing it again."""
        ...

    async def status(self, tenant_id: str, job_id: str) -> JobStatus | None:
        """Status of a job, or None if it does not exist *for that tenant*."""
        ...

    async def dead_letters(self, tenant_id: str) -> list[Job]: ...


@dataclass(frozen=True, slots=True)
class Chunk:
    # id is deterministic from (tenant_id, document_id, index): re-runs overwrite
    id: str
    tenant_id: str
    document_id: str
    text: str
    vector: list[float]


class VectorStore(Protocol):
    async def upsert(self, chunks: list[Chunk]) -> None: ...
    async def delete_document(self, tenant_id: str, document_id: str) -> None: ...
    async def search(self, tenant_id: str, vector: list[float], k: int) -> list[Chunk]:
        """Nearest chunks of that tenant only. The tenant filter is part of the signature."""
        ...


class Embedder(Protocol):
    async def embed(self, texts: list[str]) -> list[list[float]]: ...


def chunk_text(
    tenant_id: str, document_id: str, text: str, size: int = 500
) -> list[tuple[str, str]]:
    """Split text into (chunk_id, text) pairs with deterministic ids."""
    raise NotImplementedError


class IngestionWorker:
    def __init__(
        self,
        queue: JobQueue,
        store: VectorStore,
        embedder: Embedder,
        tracer: Tracer,
        max_attempts: int = 3,
    ) -> None:
        self._queue = queue
        self._store = store
        self._embedder = embedder
        self._tracer = tracer
        self._max_attempts = max_attempts

    async def run_once(self) -> bool:
        """Process one job; return False when the queue was empty.

        Delete the document's old chunks, then upsert the new ones, so a retry after a crash
        mid-document leaves no duplicates. On failure increment `attempts` and re-enqueue with
        status FAILED; after `max_attempts` move to DEAD. RUNNING and DONE are saved with
        `update`. Runs inside `Tracer.extract(job.trace)` so the worker's spans join the trace
        of the API request that enqueued the job.
        """
        raise NotImplementedError
