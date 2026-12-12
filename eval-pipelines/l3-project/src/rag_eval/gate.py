"""CI gate: absolute floors plus "not worse than the baseline beyond the noise margin"."""

from __future__ import annotations

from pydantic import BaseModel

from rag_eval.compare import Comparison


class GateConfig(BaseModel):
    floors: dict[str, float]  # higher-is-better metric -> minimum absolute value
    ceilings: dict[str, float] = {}  # lower-is-better metric (cost, latency) -> maximum value
    noise_margin: float  # largest tolerated worsening versus the baseline, in metric units
    metric_margins: dict[str, float] = {}  # per-metric override (latency in seconds, cost in USD)
    use_interval: bool = True  # fail on a worsening only when the interval excludes zero too


class GateResult(BaseModel):
    passed: bool
    reasons: list[str]  # one line per violated rule, naming metric, value and threshold


def evaluate_gate(comparison: Comparison, config: GateConfig) -> GateResult:
    """Fail when a metric is below its floor or above its ceiling, or when it got worse by more
    than its margin (`metric_margins.get(metric, noise_margin)`): worse means `-delta` for a
    `higher_is_better` metric and `+delta` for cost and latency; with `use_interval` the whole
    interval must also lie on the worse side of zero. Improvements never fail. A dataset
    mismatch always fails (the comparison is meaningless)."""
    raise NotImplementedError


def main(argv: list[str] | None = None) -> int:
    """CLI used by CI: `python -m rag_eval.gate --baseline B.json --candidate C.json
    --config G.json`. Prints the markdown report, appends it to `$GITHUB_STEP_SUMMARY` when
    set, exit code 1 when the gate fails, 0 otherwise."""
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
