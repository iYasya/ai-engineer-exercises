"""Embedding client boundary."""

from __future__ import annotations

import hashlib
from collections.abc import Sequence
from typing import Protocol


class EmbeddingError(Exception):
    """Transient provider failure; the worker retries it."""


class Embedder(Protocol):
    model: str
    dimensions: int

    def embed(self, texts: Sequence[str]) -> list[tuple[float, ...]]:
        """One vector per text, in order. Raises `EmbeddingError` on a provider failure."""
        ...


class HashEmbedder:
    """Test infrastructure, already working: deterministic pseudo-embeddings from a hash of the
    text (same text -> same vector, no semantic meaning). Counts calls and can fail on demand."""

    def __init__(self, model: str = "fake-embed-v1", dimensions: int = 8) -> None:
        self.model = model
        self.dimensions = dimensions
        self.calls = 0
        self.texts_embedded = 0
        self._failures = 0

    def fail_next(self, n: int = 1) -> None:
        self._failures = n

    def embed(self, texts: Sequence[str]) -> list[tuple[float, ...]]:
        self.calls += 1
        if self._failures > 0:
            self._failures -= 1
            raise EmbeddingError("scripted failure")
        self.texts_embedded += len(texts)
        return [self._vector(t) for t in texts]

    def _vector(self, text: str) -> tuple[float, ...]:
        digest = hashlib.sha256(f"{self.model}:{text}".encode()).digest()
        return tuple(digest[i % len(digest)] / 255.0 for i in range(self.dimensions))
