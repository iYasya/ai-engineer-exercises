"""Test plan for deduplication and held-out separation (criteria 2 and 3)."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


def test_normalize_ignores_case_whitespace_and_edge_punctuation() -> None:
    pytest.skip(TODO)


def test_ngram_jaccard_edge_cases_empty_and_identical() -> None:
    pytest.skip(TODO)


def test_dedupe_drops_exact_duplicates_and_keeps_the_first() -> None:
    pytest.skip(TODO)


def test_dedupe_drops_near_duplicates_at_the_threshold() -> None:
    pytest.skip(TODO)


def test_dedupe_reports_which_id_each_drop_duplicates() -> None:
    pytest.skip(TODO)


def test_dedupe_keeps_input_order() -> None:
    pytest.skip(TODO)


def test_drop_heldout_overlap_removes_exact_and_near_matches() -> None:
    pytest.skip(TODO)


def test_assert_no_overlap_raises_leakage_error_with_ids() -> None:
    pytest.skip(TODO)
