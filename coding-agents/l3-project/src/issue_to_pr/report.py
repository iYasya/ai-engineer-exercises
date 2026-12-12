"""Failure taxonomy and the before/after comparison for the report."""

from __future__ import annotations

from collections import Counter
from collections.abc import Sequence

from issue_to_pr.evaluation import EvalSummary
from issue_to_pr.models import FailureKind, RunRecord


def classify_failure(record: RunRecord, *, other_tests_broken: bool) -> FailureKind | None:
    """Return None for a solved run, otherwise one `FailureKind`.

    Order: `stop_reason == "budget"` -> OVER_BUDGET; `"max_turns"` or a repeated identical tool
    call (3+ times in `tool_calls`) -> LOOPED; no commit -> NO_CHANGE; `other_tests_broken` ->
    BROKE_OTHER_TESTS; a Read/Edit/Glob call in `tool_calls` whose `error`
    says the path does not exist -> FILE_NOT_FOUND; anything else -> OTHER.
    """
    raise NotImplementedError


def failure_counts(records: Sequence[RunRecord]) -> Counter[FailureKind]:
    """Count failures by kind over the unsolved records."""
    raise NotImplementedError


def compare(before: EvalSummary, after: EvalSummary) -> dict[str, float]:
    """Deltas `after - before` for `solve_rate`, `pass_hat_k`, `cost_per_solved_usd` and
    `median_duration_s`. Raise `ValueError` if the two runs used a different task count, `k` or
    attempts per task (the comparison would be meaningless). A `None` cost on either side
    is reported as `float('nan')`."""
    raise NotImplementedError
