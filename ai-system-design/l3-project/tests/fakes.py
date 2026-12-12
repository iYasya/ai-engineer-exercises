"""Working in-memory fakes: queue, vector store, scripted LLM, quota counters, spans, clock.
These are test infrastructure, not the learner's work."""

from __future__ import annotations

import math
from collections import deque

from knowledge_assistant.ingestion import Chunk, Job, JobStatus
from knowledge_assistant.llm import LlmError, LlmRequest, LlmResponse
from knowledge_assistant.tenancy import Plan
from knowledge_assistant.tracing import Span

LlmStep = LlmResponse | LlmError


class ScriptedLlm:
    """Replays one step per call (a response or an error to raise) and records requests."""

    def __init__(self, *steps: LlmStep) -> None:
        self.steps = deque(steps)
        self.requests: list[LlmRequest] = []

    async def complete(self, request: LlmRequest) -> LlmResponse:
        self.requests.append(request)
        step = self.steps.popleft()
        if isinstance(step, LlmError):
            raise step
        return step


def llm_ok(
    model: str = "small", text: str = "answer", tokens: tuple[int, int] = (100, 20)
) -> LlmResponse:
    return LlmResponse(text=text, model=model, input_tokens=tokens[0], output_tokens=tokens[1])


class FakeClock:
    def __init__(self) -> None:
        self.now = 0.0

    def advance(self, seconds: float) -> None:
        self.now += seconds


class InMemoryQuotaStore:
    """Fixed-window counters keyed by (tenant, window); a window resets when the clock passes it."""

    def __init__(self, clock: FakeClock) -> None:
        self._clock = clock
        self._counters: dict[tuple[str, str], tuple[float, int]] = {}
        self._lengths: dict[tuple[str, str], int] = {}

    async def add(self, tenant_id: str, window: str, amount: int, window_s: int) -> int:
        key = (tenant_id, window)
        self._lengths[key] = window_s
        start, total = self._counters.get(key, (self._clock.now, 0))
        if self._clock.now - start >= window_s:
            start, total = self._clock.now, 0
        total += amount
        self._counters[key] = (start, total)
        return total

    async def ttl(self, tenant_id: str, window: str) -> float:
        key = (tenant_id, window)
        if key not in self._counters:
            return 0.0
        start, _ = self._counters[key]
        return max(0.0, start + self._lengths[key] - self._clock.now)


class InMemoryQueue:
    """FIFO queue with per-tenant job status and a dead-letter list."""

    def __init__(self) -> None:
        self._pending: deque[Job] = deque()
        self._all: dict[str, Job] = {}

    async def put(self, job: Job) -> None:
        self._all[job.id] = job
        if job.status is JobStatus.DEAD:
            return
        self._pending.append(job)

    async def get(self) -> Job | None:
        return self._pending.popleft() if self._pending else None

    async def update(self, job: Job) -> None:
        self._all[job.id] = job

    async def status(self, tenant_id: str, job_id: str) -> JobStatus | None:
        job = self._all.get(job_id)
        return job.status if job and job.tenant_id == tenant_id else None

    async def dead_letters(self, tenant_id: str) -> list[Job]:
        return [
            j for j in self._all.values() if j.tenant_id == tenant_id and j.status is JobStatus.DEAD
        ]


class InMemoryVectorStore:
    """Cosine search over chunks. With `fail_after=n`, an upsert stores chunks one by one and
    raises after the n-th chunk written in total (a crash mid-document); `None` never fails."""

    def __init__(self, fail_after: int | None = None) -> None:
        self.chunks: dict[str, Chunk] = {}
        self.fail_after = fail_after
        self._written = 0

    async def upsert(self, chunks: list[Chunk]) -> None:
        for c in chunks:
            if self.fail_after is not None and self._written >= self.fail_after:
                raise RuntimeError("vector store crashed mid-upsert")
            self.chunks[c.id] = c
            self._written += 1

    async def delete_document(self, tenant_id: str, document_id: str) -> None:
        self.chunks = {
            i: c
            for i, c in self.chunks.items()
            if not (c.tenant_id == tenant_id and c.document_id == document_id)
        }

    async def search(self, tenant_id: str, vector: list[float], k: int) -> list[Chunk]:
        mine = [c for c in self.chunks.values() if c.tenant_id == tenant_id]
        return sorted(mine, key=lambda c: -_cosine(c.vector, vector))[:k]


def _cosine(a: list[float], b: list[float]) -> float:
    na, nb = math.hypot(*a), math.hypot(*b)
    return sum(x * y for x, y in zip(a, b, strict=True)) / (na * nb) if na and nb else 0.0


class HashEmbedder:
    """Deterministic 3-d embedding from text; `fail_on` makes `embed` raise for matching text."""

    def __init__(self, fail_on: str | None = None) -> None:
        self.fail_on = fail_on

    async def embed(self, texts: list[str]) -> list[list[float]]:
        if self.fail_on and any(self.fail_on in t for t in texts):
            raise RuntimeError("embedder down")
        return [
            [float(len(t) % 7 + 1), float(len(t) % 5 + 1), float(len(t) % 3 + 1)] for t in texts
        ]


class CollectingSink:
    def __init__(self) -> None:
        self.spans: list[Span] = []

    def export(self, span: Span) -> None:
        self.spans.append(span)


FREE = Plan("free", 20_000, 200_000, 5, frozenset({"small"}), 4_096)
ENTERPRISE = Plan(
    "enterprise", 100_000, 5_000_000, 600, frozenset({"small", "large", "backup"}), 16_000
)


class DictDirectory:
    """`plans`: tenant id -> plan; `api_keys`: API key -> tenant id."""

    def __init__(self, plans: dict[str, Plan], api_keys: dict[str, str] | None = None) -> None:
        self.plans = plans
        self.api_keys = api_keys or {}

    def get(self, tenant_id: str) -> Plan | None:
        return self.plans.get(tenant_id)

    def tenant_for_key(self, api_key: str) -> str | None:
        return self.api_keys.get(api_key)
