"""Fixtures. `FakeLlm`, `FakeEmbedder`, `InMemoryQueue` and `InMemoryDocumentStore` are
working test infrastructure; nothing here touches the network, Docker or a real model."""

from __future__ import annotations

import pytest

from doc_app.models import LlmAnswer, LlmUsage
from doc_app.queue import InMemoryQueue
from doc_app.store import InMemoryDocumentStore

TODO = "not written yet"


class FakeLlm:
    """Scripted stand-in for `LlmClient`: returns canned answers, or raises when `error` is set."""

    def __init__(self) -> None:
        self.error: Exception | None = None
        self.calls: list[str] = []

    async def complete(self, prompt: str) -> LlmAnswer:
        self.calls.append(prompt)
        if self.error is not None:
            raise self.error
        return LlmAnswer("ok", LlmUsage(10, 5, 0.001, 0.01))


class FakeEmbedder:
    """Deterministic 3-d vectors from the text length."""

    async def embed(self, texts: list[str]) -> list[list[float]]:
        return [[float(len(t)), float(len(t) % 7), 1.0] for t in texts]


@pytest.fixture
def store() -> InMemoryDocumentStore:
    return InMemoryDocumentStore()


@pytest.fixture
def embedder() -> FakeEmbedder:
    return FakeEmbedder()


@pytest.fixture
def queue() -> InMemoryQueue:
    return InMemoryQueue()


@pytest.fixture
def llm() -> FakeLlm:
    return FakeLlm()


@pytest.fixture(autouse=True)
def clean_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for name in ("DATABASE_URL", "REDIS_URL", "ANTHROPIC_API_KEY"):
        monkeypatch.delenv(name, raising=False)
