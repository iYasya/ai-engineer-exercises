"""Embedding providers behind one Protocol.

`FakeEmbedder` works and is what tests use. `OpenAIEmbedder` and `SentenceTransformerEmbedder`
are yours to implement; they import their SDKs lazily (extras `api` and `local`).
"""

from __future__ import annotations

import hashlib
from collections.abc import Sequence
from typing import Literal, Protocol

import numpy as np
from numpy.typing import NDArray

Kind = Literal["query", "document"]
Vectors = NDArray[np.float32]


class RateLimitError(Exception):
    """The provider asked us to slow down. Retryable; `retry_after` is seconds if known."""

    def __init__(self, message: str = "rate limited", retry_after: float | None = None) -> None:
        super().__init__(message)
        self.retry_after = retry_after


class Embedder(Protocol):
    @property
    def name(self) -> str:
        """Stable model identifier, e.g. `text-embedding-3-small`. Goes into the cache key."""
        ...

    @property
    def dimensions(self) -> int: ...

    def embed(self, texts: Sequence[str], kind: Kind) -> Vectors:
        """Embed one batch; shape `(len(texts), dimensions)`, float32.

        `kind` lets asymmetric models apply a query or document prompt. Raises `RateLimitError`
        on a 429.
        """
        ...


class FakeEmbedder:
    """Deterministic bag-of-hashed-words vectors, L2-normalised. Test infrastructure.

    Texts that share words get similar vectors, so search on a tiny corpus behaves sensibly.
    `fail_next(n)` makes the next `n` calls raise `RateLimitError`; `calls` records batch sizes.
    """

    def __init__(self, name: str = "fake-small", dimensions: int = 64) -> None:
        self._name = name
        self._dimensions = dimensions
        self._failures = 0
        self.calls: list[int] = []

    @property
    def name(self) -> str:
        return self._name

    @property
    def dimensions(self) -> int:
        return self._dimensions

    def fail_next(self, n: int) -> None:
        self._failures = n

    def embed(self, texts: Sequence[str], kind: Kind) -> Vectors:
        if self._failures > 0:
            self._failures -= 1
            raise RateLimitError(retry_after=0.0)
        self.calls.append(len(texts))
        out = np.zeros((len(texts), self._dimensions), dtype=np.float32)
        for row, text in enumerate(texts):
            for word in text.lower().split():
                digest = hashlib.sha256(f"{self._name}:{word}".encode()).digest()
                out[row, int.from_bytes(digest[:4], "big") % self._dimensions] += 1.0
        norms = np.linalg.norm(out, axis=1, keepdims=True)
        norms[norms == 0] = 1.0
        return out / norms


class OpenAIEmbedder:
    """Hosted API embedder. Map the SDK's 429 to `RateLimitError`; pass `dimensions` through."""

    def __init__(
        self, model: str = "text-embedding-3-small", dimensions: int | None = None
    ) -> None:
        raise NotImplementedError

    @property
    def name(self) -> str:
        raise NotImplementedError

    @property
    def dimensions(self) -> int:
        raise NotImplementedError

    def embed(self, texts: Sequence[str], kind: Kind) -> Vectors:
        raise NotImplementedError


class SentenceTransformerEmbedder:
    """Local model, for example `intfloat/multilingual-e5-base`. E5 models need the `query: ` and
    `passage: ` prefixes according to `kind`."""

    def __init__(self, model: str = "intfloat/multilingual-e5-base") -> None:
        raise NotImplementedError

    @property
    def name(self) -> str:
        raise NotImplementedError

    @property
    def dimensions(self) -> int:
        raise NotImplementedError

    def embed(self, texts: Sequence[str], kind: Kind) -> Vectors:
        raise NotImplementedError
