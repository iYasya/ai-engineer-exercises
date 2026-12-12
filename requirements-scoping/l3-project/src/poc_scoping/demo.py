"""The POC demo: run the extractor over the agreed test set and report acceptance metrics."""

from __future__ import annotations

from pathlib import Path

from poc_scoping.extractor import OrderExtractor
from poc_scoping.models import AcceptanceCriterion, AcceptanceReport


async def run_poc(
    extractor: OrderExtractor,
    test_set_path: Path,
    criteria: list[AcceptanceCriterion],
    concurrency: int = 4,
) -> AcceptanceReport:
    """Load the test set, extract each email (at most `concurrency` in flight), build the report.

    An extractor exception for one email counts as an empty `Order` for that email and must not
    abort the run. Output order matches test-set order.
    """
    raise NotImplementedError


def format_report(report: AcceptanceReport) -> str:
    """Human-readable table: criterion, value, threshold and PASS/FAIL per row, then the verdict."""
    raise NotImplementedError


def main() -> None:
    """CLI entry point: `--test-set PATH --criteria PATH`, uses `ClaudeOrderExtractor`.

    Run as `python -m poc_scoping.demo`. Needs `ANTHROPIC_API_KEY`; exits 0 if accepted, 1 if not.
    """
    raise NotImplementedError


if __name__ == "__main__":
    main()
