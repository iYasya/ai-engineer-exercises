"""Step 1: log every answer and link feedback to it."""

from __future__ import annotations

from datetime import date

from online_eval.models import FeedbackEvent, FeedbackKind, TraceRecord
from online_eval.store import TraceStore


def log_answer(store: TraceStore, trace: TraceRecord) -> None:
    """Persist the answer with its trace id, prompt/model versions and experiment variant.

    Raises `ValueError` on a duplicate trace id. Must not lose the trace if the request later
    fails: call it before returning the answer to the user.
    """
    raise NotImplementedError


def record_feedback(store: TraceStore, event: FeedbackEvent) -> None:
    """Link explicit (thumbs, comment) or implicit (regenerate, edit, escalation) feedback to a
    trace. Raises `KeyError` for an unknown trace id. A user changing thumbs up to thumbs down
    is two events, not an update: keep the history."""
    raise NotImplementedError


def feedback_coverage(
    store: TraceStore, day: date, kinds: set[FeedbackKind] | None = None
) -> float:
    """Share of answers created on `day` with at least one feedback event (of `kinds` when
    given, else any). Several events on one answer count once. No answers: return 0.0."""
    raise NotImplementedError
