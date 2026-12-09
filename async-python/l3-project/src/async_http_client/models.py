"""Public types of the client. Change them if your design needs to; keep them typed."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class FetchConfig:
    max_concurrency: int = 10
    timeout: float = 5.0  # seconds, per attempt
    max_retries: int = 3  # extra attempts after the first one
    backoff_base: float = 0.1  # seconds; delay = base * 2**attempt + jitter
    backoff_max: float = 5.0


@dataclass(frozen=True)
class FetchResult:
    url: str
    status_code: int | None  # None when no response was received
    error: str | None  # None on success
    attempts: int
    elapsed: float  # seconds, all attempts included

    @property
    def ok(self) -> bool:
        return self.error is None


@dataclass(frozen=True)
class BatchStats:
    total: int
    succeeded: int
    failed: int
    retries: int
    p50: float  # seconds
    p95: float  # seconds


@dataclass(frozen=True)
class BatchResult:
    results: list[FetchResult]  # same order as the input URLs
    stats: BatchStats
