"""Step 2a: the daily sample for human review."""

from __future__ import annotations

import random
from datetime import date

from online_eval.models import ReviewItem
from online_eval.store import TraceStore


def build_review_queue(
    store: TraceStore, day: date, n_random: int, rng: random.Random
) -> list[ReviewItem]:
    """Queue = `n_random` random traces of `day` + every trace with negative feedback + every
    trace where a guardrail fired. One item per trace with all its reasons (no duplicates, even
    when a random pick is also negative). Random picks come from the traces that are not already
    selected, so `n_random` extra traces are reviewed when enough exist; fewer when not. Same
    `rng` seed gives the same queue. Persists via `store.add_review_items`, so re-running the
    same day does not duplicate items."""
    raise NotImplementedError
