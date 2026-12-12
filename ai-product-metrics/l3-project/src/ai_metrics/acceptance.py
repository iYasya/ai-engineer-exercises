"""Acceptance rate in Python, to cross-check the SQL model."""

from __future__ import annotations

from collections.abc import Sequence

from ai_metrics.models import ProductEvent, SegmentRate


def acceptance_by_segment(events: Sequence[ProductEvent]) -> list[SegmentRate]:
    """Acceptance rate per (feature, segment): accepted (and edited, if you decided so) / shown.

    Count distinct `suggestion_id`, not rows, so a duplicated event does not inflate the rate.
    Segments with zero shown get `rate=None`. Output sorted by (feature, segment).
    """
    raise NotImplementedError
