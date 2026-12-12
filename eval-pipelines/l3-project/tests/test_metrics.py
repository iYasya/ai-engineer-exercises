"""Criterion 2: retrieval metrics, refusal rate, percentiles and bootstrap."""

import pytest

from tests.conftest import TODO


def test_recall_counts_relevant_sources_in_top_k() -> None:
    pytest.skip(TODO)


def test_recall_ignores_duplicates_in_retrieved() -> None:
    pytest.skip(TODO)


def test_recall_rejects_empty_relevant() -> None:
    pytest.skip(TODO)


def test_recall_rejects_k_below_one() -> None:
    pytest.skip(TODO)


def test_context_precision_rewards_relevant_hits_at_the_top() -> None:
    pytest.skip(TODO)


def test_context_precision_is_zero_without_hits() -> None:
    pytest.skip(TODO)


def test_refusal_rate_of_correct_refusals() -> None:
    pytest.skip(TODO)


def test_refusal_rate_rejects_empty_input() -> None:
    pytest.skip(TODO)


def test_percentile_interpolates_linearly() -> None:
    pytest.skip(TODO)


def test_percentile_rejects_empty_input() -> None:
    pytest.skip(TODO)


def test_bootstrap_interval_is_deterministic_for_a_seed() -> None:
    pytest.skip(TODO)


def test_bootstrap_interval_contains_the_mean() -> None:
    pytest.skip(TODO)
