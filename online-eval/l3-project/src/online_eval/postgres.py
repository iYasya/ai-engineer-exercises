"""PostgreSQL implementation of `TraceStore` and the reporting query. The DDL is in
`sql/schema.sql`, the report in `sql/negative_share.sql` (both yours to write)."""

from __future__ import annotations

from datetime import date, datetime

import psycopg

from online_eval.models import FeedbackEvent, JudgeVerdict, ReviewItem, TraceRecord


class PostgresTraceStore:
    """Implements `TraceStore` over a psycopg connection. Same contract as the in-memory fake."""

    def __init__(self, conn: psycopg.Connection[tuple[object, ...]]) -> None:
        self.conn = conn

    def create_schema(self) -> None:
        """Run `sql/schema.sql`. Safe to call twice (`IF NOT EXISTS`)."""
        raise NotImplementedError

    def add_trace(self, trace: TraceRecord) -> None:
        raise NotImplementedError

    def add_feedback(self, event: FeedbackEvent) -> None:
        raise NotImplementedError

    def add_review_items(self, items: list[ReviewItem]) -> None:
        raise NotImplementedError

    def add_verdicts(self, verdicts: list[JudgeVerdict]) -> None:
        raise NotImplementedError

    def traces_on(self, day: date) -> list[TraceRecord]:
        raise NotImplementedError

    def traces_by_id(self, trace_ids: set[str]) -> list[TraceRecord]:
        raise NotImplementedError

    def feedback_for(self, trace_ids: set[str]) -> list[FeedbackEvent]:
        raise NotImplementedError

    def review_items_on(self, day: date) -> list[ReviewItem]:
        raise NotImplementedError

    def verdicts_for(self, trace_ids: set[str]) -> list[JudgeVerdict]:
        raise NotImplementedError

    def daily_negative_share(self, since: datetime) -> list[tuple[date, str, float]]:
        """Run `sql/negative_share.sql`: (day, prompt_version, share of answers with at least
        one negative feedback event). Answers without feedback count in the denominator."""
        raise NotImplementedError
