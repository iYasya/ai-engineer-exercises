"""Storage seam. The loop talks to a `TraceStore`; tests use `InMemoryTraceStore`, production
uses PostgreSQL (`postgres.py`). Both must behave the same, so the integration tests run the
same contract against the real database."""

from __future__ import annotations

from datetime import UTC, date
from typing import Protocol

from online_eval.models import FeedbackEvent, JudgeVerdict, ReviewItem, TraceRecord


class TraceStore(Protocol):
    def add_trace(self, trace: TraceRecord) -> None:
        """Insert a trace. Raises `ValueError` when `trace_id` already exists."""
        ...

    def add_feedback(self, event: FeedbackEvent) -> None:
        """Insert a feedback event. Raises `KeyError` when its trace does not exist."""
        ...

    def add_review_items(self, items: list[ReviewItem]) -> None:
        """Insert queue items; an item with the same (trace_id, day) is ignored (idempotent)."""
        ...

    def add_verdicts(self, verdicts: list[JudgeVerdict]) -> None:
        """Insert judge verdicts; the same (trace_id, judge_version) is ignored."""
        ...

    def traces_on(self, day: date) -> list[TraceRecord]:
        """Traces created on `day` (UTC)."""
        ...

    def traces_by_id(self, trace_ids: set[str]) -> list[TraceRecord]:
        """The traces with these ids; unknown ids are left out (no error)."""
        ...

    def feedback_for(self, trace_ids: set[str]) -> list[FeedbackEvent]: ...

    def review_items_on(self, day: date) -> list[ReviewItem]: ...

    def verdicts_for(self, trace_ids: set[str]) -> list[JudgeVerdict]: ...


class InMemoryTraceStore:
    """Working fake with the same semantics as the contract above (test infrastructure)."""

    def __init__(self) -> None:
        self.traces: dict[str, TraceRecord] = {}
        self.feedback: list[FeedbackEvent] = []
        self.review: dict[tuple[str, date], ReviewItem] = {}
        self.verdicts: dict[tuple[str, str], JudgeVerdict] = {}

    def add_trace(self, trace: TraceRecord) -> None:
        if trace.trace_id in self.traces:
            raise ValueError(f"duplicate trace_id {trace.trace_id}")
        self.traces[trace.trace_id] = trace

    def add_feedback(self, event: FeedbackEvent) -> None:
        if event.trace_id not in self.traces:
            raise KeyError(event.trace_id)
        self.feedback.append(event)

    def add_review_items(self, items: list[ReviewItem]) -> None:
        for item in items:
            self.review.setdefault((item.trace_id, item.day), item)

    def add_verdicts(self, verdicts: list[JudgeVerdict]) -> None:
        for v in verdicts:
            self.verdicts.setdefault((v.trace_id, v.judge_version), v)

    def traces_on(self, day: date) -> list[TraceRecord]:
        return [t for t in self.traces.values() if t.created_at.astimezone(UTC).date() == day]

    def traces_by_id(self, trace_ids: set[str]) -> list[TraceRecord]:
        return [t for t in self.traces.values() if t.trace_id in trace_ids]

    def feedback_for(self, trace_ids: set[str]) -> list[FeedbackEvent]:
        return [f for f in self.feedback if f.trace_id in trace_ids]

    def review_items_on(self, day: date) -> list[ReviewItem]:
        return [i for i in self.review.values() if i.day == day]

    def verdicts_for(self, trace_ids: set[str]) -> list[JudgeVerdict]:
        return [v for v in self.verdicts.values() if v.trace_id in trace_ids]
