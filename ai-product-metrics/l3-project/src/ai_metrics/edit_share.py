"""Post-acceptance edit share: how much users change the AI text before saving it."""

from __future__ import annotations

from collections.abc import Sequence

from ai_metrics.models import SegmentRate, SuggestionEdited


def normalized_edit_distance(ai_text: str, final_text: str) -> float:
    """Levenshtein distance divided by the length of the longer string, in [0.0, 1.0].

    Identical strings -> 0.0; two empty strings -> 0.0; one empty and one not -> 1.0.
    Counts characters, not bytes (non-ASCII text must work).
    """
    raise NotImplementedError


def mean_edit_share(events: Sequence[SuggestionEdited], *, accepted_unchanged: int) -> SegmentRate:
    """Mean normalized distance over edited AND unchanged accepted suggestions, per slice.

    `accepted_unchanged` suggestions count as distance 0.0. Returns rate None when there is nothing
    accepted at all. Events must belong to one (feature, segment); raise ValueError otherwise.
    """
    raise NotImplementedError
