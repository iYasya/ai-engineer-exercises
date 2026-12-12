"""Filters: dedup, length, PII, quality, decontamination (project: filters)."""

from __future__ import annotations

import pytest

TODO = "write this test"


def test_exact_dedup_keeps_first_occurrence() -> None:
    """Whitespace and case differences still count as equal."""
    pytest.skip(TODO)


def test_near_dedup_removes_near_duplicates_only() -> None:
    """One changed word is removed; a different text stays."""
    pytest.skip(TODO)


def test_near_dedup_is_deterministic() -> None:
    """Same input gives the same output twice."""
    pytest.skip(TODO)


def test_length_filter_bounds_are_inclusive() -> None:
    """Use a fake count_tokens."""
    pytest.skip(TODO)


def test_pii_filter_drops_emails_and_phones() -> None:
    """Patterns match in any message."""
    pytest.skip(TODO)


def test_pii_filter_rejects_invalid_regex_early() -> None:
    """re.error at construction time."""
    pytest.skip(TODO)


def test_quality_filter_drops_truncated_short_and_off_style_answers() -> None:
    """Three separate cases."""
    pytest.skip(TODO)


def test_ngrams_normalise_and_ignore_short_texts() -> None:
    """Fewer than n words gives an empty set."""
    pytest.skip(TODO)


def test_decontaminate_removes_train_examples_sharing_a_13_gram() -> None:
    """An overlap of 12 words stays."""
    pytest.skip(TODO)
