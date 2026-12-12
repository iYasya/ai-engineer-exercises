"""Data shapes shared by the load test."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RequestSample:
    """One streamed request. `ttft_s` is `None` when no token arrived (error or timeout)."""

    ttft_s: float | None
    total_s: float
    output_chunks: int
    error: str | None = None


@dataclass(frozen=True)
class StepResult:
    """All samples of one load step run at a fixed `concurrency`."""

    concurrency: int
    samples: tuple[RequestSample, ...]


@dataclass(frozen=True)
class Slo:
    """`p95_ttft_s` is the limit; `max_error_rate` is the allowed share of failed requests;
    the error check is strict (error rate < `max_error_rate`), the TTFT check is inclusive (<=)."""

    p95_ttft_s: float
    max_error_rate: float


@dataclass(frozen=True)
class StepSummary:
    """`p50_ttft_s` and `p95_ttft_s` are `None` when the step has no successful sample.
    `requests` is the number of requests sent in the step."""

    concurrency: int
    requests: int
    p50_ttft_s: float | None
    p95_ttft_s: float | None
    error_rate: float
    meets_slo: bool
