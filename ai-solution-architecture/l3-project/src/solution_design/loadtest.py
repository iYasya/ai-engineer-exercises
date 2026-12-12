"""A small async load-test harness: drive a callable at fixed concurrency, report percentiles."""

from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field


@dataclass(frozen=True)
class LoadTestConfig:
    concurrency: int
    total_requests: int
    rate_rps: float | None = None
    """Open-loop arrival rate (the project asks for 2 RPS): start a request every `1 / rate_rps`
    seconds regardless of how long earlier ones take; `concurrency` still caps requests in
    flight. `None` = as fast as `concurrency` allows."""
    request_timeout_s: float = 30.0


@dataclass
class LoadTestResult:
    latencies_ms: list[float] = field(default_factory=list)
    """Latency of every successful request."""
    errors: int = 0
    timeouts: int = 0
    duration_s: float = 0.0

    @property
    def p50_ms(self) -> float:
        return percentile(self.latencies_ms, 50)

    @property
    def p95_ms(self) -> float:
        return percentile(self.latencies_ms, 95)

    @property
    def error_rate(self) -> float:
        """(errors + timeouts) / total attempts; 0.0 when nothing ran."""
        raise NotImplementedError


def percentile(values: list[float], pct: float) -> float:
    """Nearest-rank percentile of `values` (document your method if you pick another).

    Raises `ValueError` for an empty list or `pct` outside 0..100. Does not mutate `values`.
    """
    raise NotImplementedError


async def run_load_test(
    call: Callable[[], Awaitable[None]],
    config: LoadTestConfig,
    clock: Callable[[], float],
    sleep: Callable[[float], Awaitable[None]] = asyncio.sleep,
) -> LoadTestResult:
    """Run `call` `config.total_requests` times with at most `config.concurrency` in flight.

    Latency is measured with `clock` (seconds, monotonic; injectable so tests need no real
    time). A raised exception counts as an error. A call is a timeout when its `clock`-measured
    duration exceeds `request_timeout_s` (so a fake call that advances a fake clock past the
    limit is a timeout without real waiting) or when it is cancelled by a real-time
    `asyncio.timeout(request_timeout_s)` guard (so a hung endpoint cannot stall the run).
    Neither errors nor timeouts stop the run or contribute a latency. `duration_s` is the
    `clock` time from the first start to the last finish. With `rate_rps`, starts are spaced
    by `sleep(1 / rate_rps)` (injectable, so tests need no real time). Raises `ValueError` for
    concurrency or total_requests < 1, or `rate_rps <= 0`.
    """
    raise NotImplementedError
