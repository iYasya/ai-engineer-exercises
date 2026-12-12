"""Pure scoring functions, no database."""

import pytest

TODO = "write this test"


def test_cosine_of_identical_and_orthogonal_vectors() -> None:
    """1.0 and 0.0."""
    pytest.skip(TODO)


def test_cosine_zero_vector_is_zero_and_length_mismatch_raises() -> None:
    """Edge cases from the docstring."""
    pytest.skip(TODO)


def test_recency_is_one_now_and_half_after_one_half_life() -> None:
    """Exact values."""
    pytest.skip(TODO)


def test_combine_applies_weights() -> None:
    """A weight of 0 ignores a signal."""
    pytest.skip(TODO)


def test_rank_orders_by_score_then_newer_and_applies_limit() -> None:
    """Ties and the limit."""
    pytest.skip(TODO)
