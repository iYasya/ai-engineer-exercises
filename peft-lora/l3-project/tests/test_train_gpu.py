"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


@pytest.mark.gpu
def test_rerun_with_same_seed_gives_final_val_loss_within_2_percent() -> None:
    """Two runs on the rented 24 GB GPU; compare `TrainResult.final_val_loss`."""
    pytest.skip(TODO)


@pytest.mark.gpu
def test_train_saves_adapter_only_and_logs_params_and_curves() -> None:
    pytest.skip(TODO)


@pytest.mark.heavy
def test_train_raises_without_cuda() -> None:
    """Runs on a machine without CUDA (or with `torch.cuda.is_available` monkeypatched)."""
    pytest.skip(TODO)


@pytest.mark.gpu
def test_merge_adapter_logits_match_unmerged_on_20_prompts() -> None:
    pytest.skip(TODO)


@pytest.mark.gpu
def test_merged_and_adapter_models_both_load_in_inference_server() -> None:
    pytest.skip(TODO)
