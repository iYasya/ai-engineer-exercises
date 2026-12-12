"""Production adapters behind the protocols, exercised only by the `integration` tests
(Redis and PostgreSQL with pgvector in Docker, Ollama on the host). Unit tests use the fakes in
`tests/fakes.py`."""

from __future__ import annotations

import httpx2
from psycopg import AsyncConnection
from redis.asyncio import Redis

from knowledge_assistant.ingestion import Chunk, Job, JobStatus


class RedisJobQueue:
    """`JobQueue` on Redis. A job taken by `get` must survive a worker killed mid-job (for
    example a reliable queue with `LMOVE` into a processing list, or a stream consumer group),
    so another worker picks it up again. Statuses and dead letters are keyed by tenant."""

    def __init__(self, redis: Redis, prefix: str = "ka") -> None:
        self._redis = redis
        self._prefix = prefix

    async def put(self, job: Job) -> None:
        raise NotImplementedError

    async def get(self) -> Job | None:
        raise NotImplementedError

    async def update(self, job: Job) -> None:
        raise NotImplementedError

    async def status(self, tenant_id: str, job_id: str) -> JobStatus | None:
        raise NotImplementedError

    async def dead_letters(self, tenant_id: str) -> list[Job]:
        raise NotImplementedError


class OllamaEmbedder:
    """`Embedder` over a local Ollama server (`POST {base_url}/api/embed`, model
    `nomic-embed-text`, 768 dimensions), the real embedder for `PgVectorStore` runs, next to the
    offline `HashEmbedder` in `tests/fakes.py`. Free, but needs `ollama pull nomic-embed-text`
    first. One call embeds a whole batch; the result order matches `texts`. Raises
    `RuntimeError` (naming the URL) when the server is unreachable or returns a different number
    of vectors than texts. Exercised only by `integration` tests."""

    def __init__(
        self,
        client: httpx2.AsyncClient,
        base_url: str = "http://localhost:11434",
        model: str = "nomic-embed-text",
    ) -> None:
        self._client = client
        self._base_url = base_url
        self._model = model

    async def embed(self, texts: list[str]) -> list[list[float]]:
        raise NotImplementedError


class PgVectorStore:
    """`VectorStore` on PostgreSQL + pgvector. Every query filters by `tenant_id` (and, as a
    second line of defence, row-level security keyed by a session setting is worth trying)."""

    def __init__(self, conn: AsyncConnection) -> None:
        self._conn = conn

    async def upsert(self, chunks: list[Chunk]) -> None:
        raise NotImplementedError

    async def delete_document(self, tenant_id: str, document_id: str) -> None:
        raise NotImplementedError

    async def search(self, tenant_id: str, vector: list[float], k: int) -> list[Chunk]:
        raise NotImplementedError
