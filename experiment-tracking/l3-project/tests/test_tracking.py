"""Criterion 1: every run logs params, metrics, git commit, data version, environment."""

from __future__ import annotations

import pytest

TODO = "write this test"


def test_run_logs_every_train_config_field_as_param() -> None:
    """"""
    pytest.skip(TODO)


def test_run_logs_final_metrics_and_per_stage_train_loss_with_steps() -> None:
    """"""
    pytest.skip(TODO)


def test_run_tags_git_commit_and_dirty_flag() -> None:
    """"""
    pytest.skip(TODO)


def test_run_tags_dvc_data_version() -> None:
    """"""
    pytest.skip(TODO)


def test_run_without_dvc_file_tags_file_sha256() -> None:
    """"""
    pytest.skip(TODO)


def test_run_tags_environment_json() -> None:
    """"""
    pytest.skip(TODO)


def test_run_logs_model_with_signature_and_input_example() -> None:
    """"""
    pytest.skip(TODO)


def test_run_can_be_nested_under_parent_run() -> None:
    """"""
    pytest.skip(TODO)


def test_run_is_marked_failed_when_training_raises() -> None:
    """"""
    pytest.skip(TODO)


def test_experiment_is_created_when_missing() -> None:
    """"""
    pytest.skip(TODO)
