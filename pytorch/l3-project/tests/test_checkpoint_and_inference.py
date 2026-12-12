"""Checkpoint format, safe loading and inference on a fixed input."""

import pytest

TODO = "write this test"


def test_checkpoint_round_trips_every_field() -> None:
    pytest.skip(TODO)


def test_save_is_atomic_and_leaves_no_partial_file_when_writing_fails() -> None:
    pytest.skip(TODO)


def test_load_checkpoint_uses_weights_only_and_rejects_a_pickled_arbitrary_object() -> None:
    """Save a file containing a custom class instance with `torch.save`; loading must raise
    `ValueError`, not execute anything."""
    pytest.skip(TODO)


def test_load_checkpoint_rejects_missing_file_and_missing_keys() -> None:
    pytest.skip(TODO)


def test_predict_returns_the_expected_class_for_a_fixed_input() -> None:
    """Use a tiny checkpoint built in the test (hand-set weights), so the answer is known."""
    pytest.skip(TODO)


def test_predict_rejects_missing_and_extra_feature_columns() -> None:
    pytest.skip(TODO)


def test_predict_applies_the_stored_standardisation() -> None:
    pytest.skip(TODO)
