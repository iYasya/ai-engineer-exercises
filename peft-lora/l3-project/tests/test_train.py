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


def test_estimate_memory_orders_full_above_lora_above_qlora() -> None:
    pytest.skip(TODO)


def test_estimate_memory_rejects_unknown_mode() -> None:
    pytest.skip(TODO)


def test_sweep_runs_every_lr_rank_pair_in_grid_order() -> None:
    """Inject a recording `train_fn`; no GPU."""
    pytest.skip(TODO)


def test_sweep_uses_distinct_output_dirs_run_names_and_trackers() -> None:
    pytest.skip(TODO)


def test_main_exits_nonzero_on_invalid_config() -> None:
    pytest.skip(TODO)
