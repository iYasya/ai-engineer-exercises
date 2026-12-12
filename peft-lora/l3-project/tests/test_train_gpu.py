"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


@pytest.mark.gpu
def test_train_reproduces_loss_curve_with_same_seed_on_24gb_gpu() -> None:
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
