"""Compare two runs: metric deltas with intervals and the cases that broke."""

from __future__ import annotations

from pydantic import BaseModel

from rag_eval.models import RunRecord


class MetricDelta(BaseModel):
    metric: str
    baseline: float
    candidate: float
    delta: float
    interval: tuple[float, float]  # bootstrap interval of the paired per-case difference
    higher_is_better: bool  # False for cost_usd and latency_s: an increase there is a regression


class Comparison(BaseModel):
    metrics: list[MetricDelta]
    broke: list[str]  # case ids PASSED in the baseline and FAILED in the candidate
    fixed: list[str]  # the opposite
    only_in_one_run: list[str]  # cases present in just one run (never silently dropped)
    dataset_mismatch: bool  # the two runs used different dataset versions


def compare_runs(baseline: RunRecord, candidate: RunRecord) -> Comparison:
    """Pair results by `case_id`. A case with ERROR in either run is excluded from the metric
    deltas and the broke/fixed lists. Deltas are candidate minus baseline; `higher_is_better`
    tells the gate which sign is a regression (False for cost and latency)."""
    raise NotImplementedError


def render_markdown(comparison: Comparison, baseline: RunRecord, candidate: RunRecord) -> str:
    """Report for `$GITHUB_STEP_SUMMARY`: the version table of both runs, a metric table with
    deltas and intervals, and the list of broken cases with links to their traces."""
    raise NotImplementedError
