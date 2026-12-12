"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_compare_requires_200_heldout_examples() -> None:
    pytest.skip(TODO)


def test_compare_rejects_duplicate_ids() -> None:
    pytest.skip(TODO)


def test_compare_rejects_shots_overlapping_heldout() -> None:
    pytest.skip(TODO)


def test_compare_scores_each_system_on_same_examples() -> None:
    pytest.skip(TODO)


def test_compare_lists_exact_match_failures_per_system() -> None:
    pytest.skip(TODO)


def test_compare_propagates_extractor_errors() -> None:
    pytest.skip(TODO)


def test_render_report_sorts_by_f1_and_keeps_ties_in_order() -> None:
    pytest.skip(TODO)
