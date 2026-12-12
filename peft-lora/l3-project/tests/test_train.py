"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


@pytest.mark.heavy
def test_build_bnb_config_is_nf4_double_quant_bf16() -> None:
    pytest.skip(TODO)


@pytest.mark.heavy
def test_build_lora_config_all_linear_and_attention_only() -> None:
    pytest.skip(TODO)


@pytest.mark.heavy
def test_build_lora_config_rejects_empty_target_modules() -> None:
    pytest.skip(TODO)


def test_estimate_trainable_params_matches_hand_calculation_for_one_layer() -> None:
    pytest.skip(TODO)


def test_estimate_trainable_params_scales_with_rank_and_layers() -> None:
    pytest.skip(TODO)


def test_main_exits_nonzero_on_invalid_config() -> None:
    pytest.skip(TODO)
