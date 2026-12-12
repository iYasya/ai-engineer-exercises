"""Test plan for the baseline comparison (criterion 4)."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


def test_bootstrap_ci_is_deterministic_and_brackets_the_mean() -> None:
    pytest.skip(TODO)


def test_bootstrap_ci_rejects_empty_input() -> None:
    pytest.skip(TODO)


def test_compare_uses_the_same_seeds_for_baseline_and_augmented() -> None:
    pytest.skip(TODO)


def test_compare_reports_a_positive_delta_when_synthetic_data_helps() -> None:
    pytest.skip(TODO)


def test_compare_reports_a_zero_delta_interval_when_it_does_not() -> None:
    pytest.skip(TODO)


def test_compare_rejects_fewer_than_three_seeds() -> None:
    pytest.skip(TODO)


def test_tfidf_task_returns_macro_f1_on_the_heldout_set() -> None:
    """`pytest.importorskip("sklearn")` (needs `uv sync --extra downstream`); train on a few
    seeded examples per category and check the score is in [0, 1]."""
    pytest.skip(TODO)


def test_tfidf_task_is_deterministic_for_a_seed() -> None:
    pytest.skip(TODO)


def test_compare_never_scores_synthetic_data_alone() -> None:
    pytest.skip(TODO)
