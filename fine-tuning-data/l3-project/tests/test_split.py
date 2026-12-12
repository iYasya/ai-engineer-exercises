"""Leak-free split (project: no customer or 13-gram overlap)."""

from __future__ import annotations

import pytest

TODO = "write this test"


def test_test_split_does_not_overlap_train_by_customer() -> None:
    """customer_overlap is empty for every pair."""
    pytest.skip(TODO)


def test_test_split_does_not_overlap_train_by_13_grams() -> None:
    """ngram_overlap is empty after decontaminate."""
    pytest.skip(TODO)


def test_split_is_deterministic_for_a_seed() -> None:
    """Same seed gives the same split."""
    pytest.skip(TODO)


def test_split_fractions_are_roughly_respected() -> None:
    """Within a tolerance."""
    pytest.skip(TODO)


def test_invalid_fractions_raise() -> None:
    """val + test >= 1."""
    pytest.skip(TODO)


def test_overlap_helpers_detect_a_planted_leak() -> None:
    """Plant one shared customer and one shared 13-gram."""
    pytest.skip(TODO)
