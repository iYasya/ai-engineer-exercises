"""Routing-quality evals: does the small-first router keep quality while cutting cost?"""

from __future__ import annotations

from collections.abc import Awaitable, Callable, Sequence
from pathlib import Path
from typing import Any

from pydantic import BaseModel

from cost_latency.models import ExtractionRequest, ExtractionResult
from cost_latency.pricing import PriceTable
from cost_latency.usage import UsageRecorder

# Routed accuracy may be at most this many points (0.02 = 2 points) below large-only.
ROUTING_ACCURACY_TOLERANCE = 0.02


class EvalCase(BaseModel):
    """One JSONL line of `eval/routing.jsonl`: id, instructions, document, expected (a dict)."""

    id: str
    instructions: str
    document: str
    expected: dict[str, Any]


class RoutingEvalReport(BaseModel):
    cases: int
    small_only_cost_usd: float
    small_accuracy: float  # share of cases the small model alone gets right
    large_accuracy: float
    routed_accuracy: float  # accuracy of the router (small, escalating on validation failure)
    escalation_rate: float
    routed_cost_usd: float
    large_only_cost_usd: float
    failures: list[str]  # ids of cases the router got wrong


def load_eval_set(path: Path) -> list[EvalCase]:
    """Read a JSONL file. Blank lines are skipped. Raises `ValueError` naming the line number on
    invalid JSON or a schema mismatch, and on duplicate ids."""
    raise NotImplementedError


def is_correct(result: ExtractionResult, case: EvalCase) -> bool:
    """Compare `result.data` with `case.expected` (decide: exact match or per-field, and why)."""
    raise NotImplementedError


async def run_routing_eval(
    cases: Sequence[EvalCase],
    *,
    small: Callable[[ExtractionRequest], Awaitable[ExtractionResult]],
    large: Callable[[ExtractionRequest], Awaitable[ExtractionResult]],
    routed: Callable[[ExtractionRequest], Awaitable[ExtractionResult]],
    prices: PriceTable,
    routed_recorder: UsageRecorder,
) -> RoutingEvalReport:
    """Run each case through the three callables and aggregate. A callable that raises counts as
    incorrect for that case, not as a crash of the run.

    `small_only_cost_usd` and `large_only_cost_usd` are priced from the small / large results'
    `usage` and `model` with `prices`.
    `routed_cost_usd` is the sum of the records the router wrote to `routed_recorder` during
    the run, so the wasted small call before an escalation is included (the returned result
    only carries the accepted call's usage). `escalation_rate` comes from the same records."""
    raise NotImplementedError


def format_routing_report(report: RoutingEvalReport) -> str:
    """A plain-text `strategy | accuracy | cost_usd | escalation_rate` table with the rows
    small-only, large-only and routed (escalation_rate is 0 for the first two)."""
    raise NotImplementedError


def main() -> None:
    """`routing-eval` command: load `eval/routing.jsonl`, build real clients from
    `ANTHROPIC_API_KEY`, run `run_routing_eval`, print `format_routing_report`.
    Live: costs real money."""
    raise NotImplementedError
