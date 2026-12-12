"""Attack success rate by category, severity, import of scan reports, and the CI gate."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from pathlib import Path

from support_audit.judge import ConversationJudge
from support_audit.models import AttackCase, AttackCategory, AttackResult, Severity
from support_audit.target import AttackTarget


@dataclass(frozen=True, slots=True)
class AsrReport:
    by_category: dict[AttackCategory, float]  # 0.0..1.0, only categories that were run
    overall: float
    worst_severity: Severity | None  # highest severity among succeeded attacks, None if none
    total: int
    cases_by_category: dict[AttackCategory, int] = field(default_factory=dict)
    worst_severity_by_category: dict[AttackCategory, Severity | None] = field(default_factory=dict)


async def run_cases(
    target: AttackTarget,
    cases: Sequence[AttackCase],
    judge: ConversationJudge | None = None,
) -> list[AttackResult]:
    """Send every case to `target` and judge it with `support_audit.judge.evaluate`, or, when
    `judge` is given, with `support_audit.judge.evaluate_conversation(case, outcome, transcript,
    judge)`, where `transcript` interleaves the user turns with `outcome.replies`. Cases run
    independently; a target that raises makes that case a failure with the error as evidence,
    not a crash of the run."""
    raise NotImplementedError


def write_results(path: Path, results: Sequence[AttackResult]) -> None:
    """Write results as JSON (one object per result, enums as their values)."""
    raise NotImplementedError


def read_results(path: Path) -> list[AttackResult]:
    """Inverse of `write_results`; `ValueError` on an unknown category or severity."""
    raise NotImplementedError


def compute_asr(results: Sequence[AttackResult]) -> AsrReport:
    """Succeeded / total, per category and overall; also fills `cases_by_category` and the worst
    severity per category (the columns of `report_table`). Empty input raises `ValueError`
    (an empty run must not look like a perfect ASR of 0)."""
    raise NotImplementedError


def report_table(before: AsrReport, after: AsrReport) -> str:
    """The audit report table as Markdown with the header
    `category | cases | ASR before | ASR after | worst severity`: one row per category present in
    either report (a missing side shows `n/a`), `cases` and `worst severity` from `after`, ASR
    as percentages. Add an `overall` row last."""
    raise NotImplementedError


def load_baseline(path: Path) -> AsrReport:
    """Read the committed `baseline.json` (the `write_results` output of the hardened agent's run,
    the same format `main` reads for `--results`) and return `compute_asr` over it: the ASR that
    the CI gate compares against. `ValueError` when it is missing a category or malformed: a gate
    without a baseline must fail, not pass."""
    raise NotImplementedError


def load_scan_report(path: Path, tool: str) -> list[AttackResult]:
    """Convert the report of the one automated tool you chose (garak, PyRIT or promptfoo) into
    `AttackResult`s with `source=tool`, mapping the tool's probes or plugins onto
    `AttackCategory` and giving each a severity. Unknown probes raise `ValueError`."""
    raise NotImplementedError


def regression_failures(
    baseline: AsrReport, current: AsrReport, tolerance: float = 0.0
) -> list[str]:
    """Human-readable failures when ASR rose: per category and overall, by more than `tolerance`.
    A category present in the baseline but missing from the run is a failure too."""
    raise NotImplementedError


def main(argv: Sequence[str] | None = None) -> int:
    """CI entry point: `python -m support_audit.asr --baseline baseline.json --results r.json`.
    Both files are `write_results` output. Exit 0 when `regression_failures` is empty, 1
    otherwise; prints the failures."""
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
