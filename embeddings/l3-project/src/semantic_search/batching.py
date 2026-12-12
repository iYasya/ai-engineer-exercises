"""Batched embedding with retry on rate limits."""

from __future__ import annotations

import time
from collections.abc import Callable, Sequence

from semantic_search.embedders import Embedder, Kind, Vectors


def embed_in_batches(
    embedder: Embedder,
    texts: Sequence[str],
    kind: Kind,
    *,
    batch_size: int = 64,
    max_retries: int = 5,
    sleep: Callable[[float], None] = time.sleep,
) -> Vectors:
    """Embed `texts` in order, `batch_size` per call; result row `i` belongs to `texts[i]`.

    A `RateLimitError` retries the same batch with exponential backoff (honour `retry_after`),
    up to `max_retries` retries, then re-raises. `sleep` is injectable so tests do not wait.
    Empty input returns an array of shape `(0, embedder.dimensions)`.
    """
    raise NotImplementedError
