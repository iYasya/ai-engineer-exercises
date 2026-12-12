"""Check functions, one per `CheckKind`. Each takes the rows and the `CheckSpec` and returns a
`CheckResult`. Pure functions: no I/O, the clock and history are passed in."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from datetime import datetime

from kb_quality.models import CheckKind, CheckResult, CheckSpec, Row

CheckFn = Callable[[Sequence[Row], CheckSpec], CheckResult]


def check_schema(rows: Sequence[Row], spec: CheckSpec) -> CheckResult:
    """`spec.params`: `required` (column -> type name), `not_null` (columns), `allowed` (column ->
    list of values). A row fails with one `RowFailure` per violated rule. Missing column, wrong
    type and null in a `not_null` column are different reasons."""
    raise NotImplementedError


def check_unique(rows: Sequence[Row], spec: CheckSpec) -> CheckResult:
    """`spec.params["columns"]`: the key. Every row of a duplicated key fails, not just the second
    one, so the quarantine shows all conflicting records. Null keys are not duplicates of each
    other (the schema check reports them)."""
    raise NotImplementedError


def check_freshness(rows: Sequence[Row], spec: CheckSpec, now: datetime) -> CheckResult:
    """`spec.params`: `column`, `max_age_hours`. Dataset-level: passes if the newest value is no
    older than the limit. A timestamp in the future fails the row. An empty dataset fails."""
    raise NotImplementedError


def check_volume(rows: Sequence[Row], spec: CheckSpec, history: Sequence[int]) -> CheckResult:
    """`spec.params["max_drop_pct"]` (default 30). `history` holds the last row counts, newest
    last; compare `len(rows)` with their median. Fewer than 3 historical runs: pass and say so in
    `detail`. A growth never fails."""
    raise NotImplementedError


def check_text_quality(rows: Sequence[Row], spec: CheckSpec) -> CheckResult:
    """`spec.params`: `column`, `min_words`, `max_non_alpha_ratio`, `max_repeated_line_ratio`,
    `languages`. One failure per violated rule, so the daily report can say which filter removed
    what. Language detection is your choice (a simple heuristic or a library)."""
    raise NotImplementedError


ROW_CHECKS: dict[CheckKind, CheckFn] = {}  # TODO: fill with the functions that need no extras
