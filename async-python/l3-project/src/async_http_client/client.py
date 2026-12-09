"""The concurrent fetcher. Implement the functions below."""

from __future__ import annotations

from collections.abc import Sequence

import httpx2

from async_http_client.models import BatchResult, BatchStats, FetchConfig, FetchResult


async def fetch_all(
    urls: Sequence[str],
    config: FetchConfig | None = None,
    *,
    client: httpx2.AsyncClient | None = None,
) -> BatchResult:
    """Fetch every URL concurrently and return a result for each, in input order.

    - At most `config.max_concurrency` requests are in flight at once.
    - Each attempt is bounded by `config.timeout`.
    - Timeouts, transport errors and 5xx responses are retried with exponential
      backoff and jitter, up to `config.max_retries` times; 4xx responses are not.
    - One failing URL never fails the batch: it becomes a `FetchResult` with `error` set.
    - `client` lets tests pass an `AsyncClient` built on `httpx2.MockTransport`;
      without it the function creates and closes its own client.
    """
    raise NotImplementedError


def summarize(results: Sequence[FetchResult]) -> BatchStats:
    """Counts, retries (attempts beyond the first) and p50/p95 of `elapsed`."""
    raise NotImplementedError
