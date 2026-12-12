"""Memory, concurrency, throughput and latency per variant."""

from __future__ import annotations

from collections.abc import Sequence

from quant_study.backend import ServingBackend
from quant_study.models import LoadResult, PerformanceRow, ServerInfo, StudyPlan


def parse_startup_log(log: str) -> ServerInfo:
    """Extract memory and concurrency from vLLM startup output.

    Looks for the model-weights line (`Model loading took X GiB`), the line
    `GPU KV cache size: N tokens` (thousands separators allowed) and
    `Maximum concurrency for M tokens per request: X.XXx`. Raises `ValueError` naming the
    missing field when a line is absent. Check the exact wording against the vLLM version you run.
    """
    raise NotImplementedError


def percentile(values: Sequence[float], q: float) -> float:
    """Linear-interpolated percentile, `q` in [0, 100]. Raises `ValueError` on empty input
    or `q` outside the range. `percentile(v, 50)` is the p50 latency."""
    raise NotImplementedError


def summarize(variant: str, info: ServerInfo, load: LoadResult) -> PerformanceRow:
    """Build one table row: throughput is output tokens / wall time; latency is p50 of
    `load.latencies_s`. Raises `ValueError` when `wall_time_s <= 0` or there are no latencies."""
    raise NotImplementedError


def measure_all(
    plan: StudyPlan, backend: ServingBackend, prompts: Sequence[str]
) -> list[PerformanceRow]:
    """Start each variant with the same `plan.vllm`, run the same `prompts` load test at
    `plan.load_concurrency`, stop the server (even when the run fails) and return one row per
    variant in plan order."""
    raise NotImplementedError
