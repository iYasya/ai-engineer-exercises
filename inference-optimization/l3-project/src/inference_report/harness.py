"""The benchmark harness: one config, one request rate, one reproducible run."""

from __future__ import annotations

from collections.abc import Callable, Sequence

from inference_report.client import StreamingClient
from inference_report.models import (
    ConfigReport,
    LengthDistribution,
    RequestResult,
    ServerConfig,
    Slo,
)

ClientFactory = Callable[[ServerConfig], StreamingClient]
"""Returns a fresh client for one config (a new `FakeEngine` in tests; a `VllmStreamClient` for
the server started with that config's `vllm_args` in a live run)."""


async def run_benchmark(
    client: StreamingClient,
    dist: LengthDistribution,
    *,
    num_requests: int,
    request_rate: float,
    seed: int,
) -> list[RequestResult]:
    """Sample the workload, schedule Poisson arrivals and collect one result per request.

    Results come back ordered by `request_id`. The same seed against the same deterministic
    client gives identical results. A failed request is kept with its `error`, not dropped.
    """
    raise NotImplementedError


def summarize(
    config: ServerConfig, results: list[RequestResult], slo: Slo, request_rate: float
) -> ConfigReport:
    """Turn raw results into a report row: p95 TTFT and ITL, throughput, goodput, cost per 1M."""
    raise NotImplementedError


async def run_sweep(
    configs: Sequence[ServerConfig],
    client_for: ClientFactory,
    dist: LengthDistribution,
    slo: Slo,
    *,
    num_requests: int,
    request_rate: float,
    seed: int,
) -> list[ConfigReport]:
    """Benchmark the baseline (`configs[0]`) and every optimization separately, with the same
    workload (`dist`, `num_requests`, `request_rate`, `seed`) and a fresh client per config;
    one report per config, in input order.

    `ValueError` when there are fewer than three optimizations after the baseline, names repeat,
    or an optimization's `vllm_args` differ from the baseline's in more or less than exactly one
    flag (each optimization is measured on its own).
    """
    raise NotImplementedError
