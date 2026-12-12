"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_validate_adapter_dir_accepts_adapter_only_directory() -> None:
    pytest.skip(TODO)


def test_validate_adapter_dir_reports_missing_config_weights_and_tokenizer() -> None:
    pytest.skip(TODO)


def test_validate_adapter_dir_rejects_base_weights_mixed_in() -> None:
    pytest.skip(TODO)


def test_publish_adapter_refuses_invalid_dir_before_any_upload() -> None:
    pytest.skip(TODO)


@pytest.mark.live
def test_publish_adapter_to_private_hub_repo() -> None:
    """Needs HF_TOKEN; the repo holds no base-model weights."""
    pytest.skip(TODO)


def test_adapter_size_ratio_is_far_below_one() -> None:
    pytest.skip(TODO)


def test_adapter_size_ratio_rejects_non_positive_base() -> None:
    pytest.skip(TODO)


def test_max_logit_diff_zero_for_identical_and_raises_on_shape_mismatch() -> None:
    pytest.skip(TODO)


def test_build_serve_command_lora_includes_adapter_not_merged() -> None:
    pytest.skip(TODO)


def test_build_serve_command_merged_points_at_merged_dir() -> None:
    pytest.skip(TODO)


def test_build_serve_command_requires_exactly_one_of_adapter_or_merged() -> None:
    pytest.skip(TODO)
