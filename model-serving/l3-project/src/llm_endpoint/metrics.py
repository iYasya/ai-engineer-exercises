"""Reading vLLM's Prometheus text exposition (for the load test and smoke checks)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class EngineSnapshot:
    """Gauges at one scrape; `None` when the metric is absent (older or newer vLLM names)."""

    running: float | None
    waiting: float | None
    kv_cache_usage: float | None


def parse_engine_snapshot(exposition: str) -> EngineSnapshot:
    """Extract `vllm:num_requests_running`, `vllm:num_requests_waiting` and
    `vllm:kv_cache_usage_perc` from `/metrics` text (use `prometheus_client.parser`).
    Labelled series are summed per metric name. Unknown lines are ignored; malformed input
    raises `ValueError`."""
    raise NotImplementedError
