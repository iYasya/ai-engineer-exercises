"""The daily quality report."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import date

from kb_quality.models import Boundary, BoundaryReport
from kb_quality.quarantine import QuarantineStore
from kb_quality.registry import SuiteRegistry


@dataclass(frozen=True)
class CheckLine:
    boundary: Boundary
    check_name: str
    check_version: int
    checked: int
    rejected: int
    passed_runs: int
    failed_runs: int


@dataclass(frozen=True)
class DailyReport:
    day: date
    lines: tuple[CheckLine, ...]
    blocked_runs: tuple[str, ...]  # run ids

    def to_markdown(self) -> str:
        """One table: boundary, check, version, checked, rejected, status. Blocked runs first."""
        raise NotImplementedError


def build_daily_report(
    day: date,
    reports: Sequence[BoundaryReport],
    quarantine: QuarantineStore,
    registry: SuiteRegistry,
) -> DailyReport:
    """Counts per check for `day` (a UTC date). `reports` are that day's boundary reports (the
    caller selects them). `rejected` comes from `quarantine.counts_by_check(boundary, day)` so
    the report and the table cannot disagree. Every live check of every boundary in `registry`
    gets a line: a check that did not run appears with `checked == 0`, not as a missing line."""
    raise NotImplementedError
