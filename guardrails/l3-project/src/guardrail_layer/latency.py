"""Measure the latency the input rails add to the wrapped generation."""

from __future__ import annotations

from pydantic import BaseModel

from guardrail_layer.middleware import GuardrailMiddleware


class LatencyReport(BaseModel):
    baseline_p95_ms: float
    guarded_p95_ms: float
    added_p95_ms: float
    runs: int


def percentile(values: list[float], q: float) -> float:
    """Linear-interpolated percentile, `q` in [0, 100]. `ValueError` on empty input or bad `q`."""
    raise NotImplementedError


async def measure_added_latency(
    middleware: GuardrailMiddleware, route: str, prompts: list[str], runs: int
) -> LatencyReport:
    """Time `middleware.generate(prompt)` alone (baseline) and `middleware.handle(route, prompt)`
    (guarded) over `runs` calls each, round-robin over `prompts`, and report p95 and the
    difference. Use `time.perf_counter`; for the real measurement use real or realistically
    delayed rails, not instant fakes."""
    raise NotImplementedError
