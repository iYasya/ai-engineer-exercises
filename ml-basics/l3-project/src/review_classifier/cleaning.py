"""Text cleaning that runs before the split."""

from __future__ import annotations

import pandas as pd

from review_classifier.models import CleaningReport

MIN_TEXT_CHARS = 20


def strip_html(text: str) -> str:
    """Remove HTML tags and decode entities, collapsing runs of whitespace to one space."""
    raise NotImplementedError


def clean_reviews(
    df: pd.DataFrame, min_chars: int = MIN_TEXT_CHARS
) -> tuple[pd.DataFrame, CleaningReport]:
    """Return a cleaned copy of `df` and a report of what was removed.

    Steps, in this order: strip HTML markup; drop empty/missing texts; drop texts shorter than
    `min_chars` after stripping; drop duplicate texts, where two texts are duplicates if they
    are equal after normalisation (lower-case, whitespace collapsed and trimmed: the same rule
    `splitting.assert_no_overlap` uses, so share one helper). Define and document what happens
    when duplicates carry different labels (keeping either would hide label noise).
    The input frame is never mutated and the result has a reset index.
    Raises `ValueError` if the `text` or `label` column is missing.
    """
    raise NotImplementedError


def format_cleaning_report(report: CleaningReport) -> str:
    """Render the rows removed per reason (empty, too short, duplicates) plus rows in and out.

    The text is printed by the CLI and pasted into the README, so one reason per line with its
    count; the counts in the text must equal the fields of `report`.
    """
    raise NotImplementedError
