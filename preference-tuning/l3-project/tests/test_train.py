"""Test plan for criterion 2: one training script, run stored in the tracker."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


def test_config_params_contains_beta_dataset_version_and_sft_model() -> None:
    pytest.skip(TODO)


def test_build_trainer_args_carries_beta_seed_and_disables_builtin_reporting() -> None:
    pytest.skip(TODO)


def test_build_trainer_args_needs_no_heavy_imports() -> None:
    pytest.skip(TODO)


def test_run_dpo_logs_params_metrics_and_adapter_artifact_to_the_tracker() -> None:
    pytest.skip(TODO)


def test_run_dpo_forwards_rewards_margins_and_accuracies_per_step() -> None:
    pytest.skip(TODO)


def test_run_dpo_ends_the_run_when_training_fails() -> None:
    pytest.skip(TODO)


def test_parse_args_builds_a_config_from_cli_arguments() -> None:
    """Save a dataset with `save_dataset` into `tmp_path` first."""
    pytest.skip(TODO)
