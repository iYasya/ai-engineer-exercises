"""Background worker: consumes ingest jobs and indexes documents into pgvector."""

from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Callable

from doc_app.llm import Llm
from doc_app.models import IngestJob
from doc_app.queue import JobQueue
from doc_app.store import DocumentStore, Embedder


async def process_job(job: IngestJob, store: DocumentStore, embedder: Embedder, llm: Llm) -> None:
    """Index one document: `store.load_document`, chunk it, embed the chunks, summarise via the
    LLM, `store.replace_index`, all inside `bind_request_id(job.request_id)`, so its logs carry
    the upload's request id.

    Contract: idempotent (re-running the same job does not duplicate rows). Raises
    `LlmUnavailable` when the provider is down so the caller can retry later.
    """
    raise NotImplementedError


async def run_worker(
    queue: JobQueue,
    store: DocumentStore,
    embedder: Embedder,
    llm: Llm,
    stop: asyncio.Event,
    *,
    max_attempts: int = 5,
    retry_delay_seconds: float = 10.0,
    sleep: Callable[[float], Awaitable[None]] = asyncio.sleep,
    heartbeat: Callable[[], None] | None = None,
) -> None:
    """Consume jobs until `stop` is set.

    Contract: finishes the current job on shutdown (SIGTERM from Docker), never exits on a
    single job's failure, retries `LlmUnavailable` after `retry_delay_seconds` (via the injected
    `sleep`) by re-enqueueing with `job.attempts + 1`; once `max_attempts` is reached,
    `queue.dead_letter(job)` and logs it. Calls `heartbeat` on every loop turn (`main` wires it
    to something the container health check reads, e.g. touching a file).
    """
    raise NotImplementedError


def main() -> None:
    """Entrypoint (`python -m doc_app.worker`): load settings, configure logging, start the
    metrics server, wire the `RedisQueue`, `PgDocumentStore`, `OllamaEmbedder` and `LlmClient`,
    install SIGTERM/SIGINT handlers that set `stop`."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
