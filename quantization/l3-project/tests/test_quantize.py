"""Test plan: producing the quantized checkpoints."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_select_calibration_is_deterministic_and_sized() -> None:
    pytest.skip(TODO)


def test_select_calibration_rejects_size_outside_256_to_512() -> None:
    pytest.skip(TODO)


def test_quantize_rejects_baseline_and_bitsandbytes_variants() -> None:
    pytest.skip(TODO)


def test_quantize_rejects_calibration_size_mismatch_before_importing_llmcompressor() -> None:
    pytest.skip(TODO)


@pytest.mark.gpu
def test_quantized_checkpoint_loads_in_vllm() -> None:
    """Needs the `gpu` extra, a CUDA GPU and the base weights; deselected by default."""
    pytest.skip(TODO)
