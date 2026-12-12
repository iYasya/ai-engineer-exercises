"""Runs a boundary's suite and decides whether the pipeline may continue."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from datetime import datetime

from kb_quality.models import Boundary, BoundaryReport, Row
from kb_quality.quarantine import QuarantineStore
from kb_quality.registry import SuiteRegistry


class PublishBlocked(Exception):
    """A blocking check failed. Carries the `BoundaryReport` so the caller can log it."""

    def __init__(self, report: BoundaryReport) -> None:
        super().__init__(f"{report.boundary} blocked in run {report.run_id}")
        self.report = report


class QualityGate:
    def __init__(
        self,
        registry: SuiteRegistry,
        quarantine: QuarantineStore,
        now: Callable[[], datetime],
        volume_history: Callable[[Boundary], Sequence[int]],
    ) -> None:
        self.registry = registry
        self.quarantine = quarantine
        self.now = now
        self.volume_history = volume_history

    def run_boundary(self, run_id: str, boundary: Boundary, rows: Sequence[Row]) -> BoundaryReport:
        """Run every live check of `boundary`. Failed rows go to the quarantine with check name,
        version and reason, once per (row, check). `clean_rows` are rows with no failure from any
        check. A dataset-level failure (freshness, volume) blocks without quarantining rows.
        Never raises for bad data; it reports."""
        raise NotImplementedError

    def require_publishable(self, reports: Sequence[BoundaryReport]) -> None:
        """Raise `PublishBlocked` for the first blocked report. Call this right before the index
        write, so a failing blocking check stops the publish step."""
        raise NotImplementedError
