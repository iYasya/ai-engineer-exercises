"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_training_arguments_evaluate_and_save_every_epoch_and_load_best() -> None:
    pytest.skip(TODO)


def test_training_arguments_select_best_model_by_macro_f1() -> None:
    pytest.skip(TODO)


def test_train_rejects_unpinned_revision() -> None:
    pytest.skip(TODO)


def test_reproducibility_gap_in_percentage_points() -> None:
    pytest.skip(TODO)


def test_cli_exits_nonzero_on_invalid_config() -> None:
    pytest.skip(TODO)


@pytest.mark.heavy
def test_same_seed_reproduces_macro_f1_within_one_point() -> None:
    pytest.skip(TODO)


@pytest.mark.heavy
def test_best_checkpoint_has_highest_validation_macro_f1() -> None:
    pytest.skip(TODO)
