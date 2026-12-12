"""Test plan for attention: softmax, causal mask, scaled dot-product, multi-head."""

from __future__ import annotations

import pytest


def test_softmax_rows_sum_to_one() -> None:
    pytest.skip("TODO")


def test_softmax_is_stable_for_large_inputs() -> None:
    """softmax([1000, 1001, 1002]) must not overflow or return nan."""
    pytest.skip("TODO")


def test_softmax_gives_zero_weight_to_minus_inf() -> None:
    pytest.skip("TODO")


def test_causal_mask_is_lower_triangular() -> None:
    pytest.skip("TODO")


def test_attention_output_and_weights_shapes() -> None:
    """q, k, v of (4, 8) -> output (4, 8), weights (4, 4)."""
    pytest.skip("TODO")


def test_attention_weight_rows_sum_to_one() -> None:
    pytest.skip("TODO")


def test_attention_matches_manual_computation_on_a_known_example() -> None:
    """Hand-computed values for 2 tokens, d=2."""
    pytest.skip("TODO")


def test_causal_attention_weights_above_the_diagonal_are_zero() -> None:
    pytest.skip("TODO")


def test_changing_a_future_token_does_not_change_earlier_outputs() -> None:
    pytest.skip("TODO")


def test_attention_rejects_mismatched_shapes() -> None:
    pytest.skip("TODO")


def test_multi_head_output_shape() -> None:
    pytest.skip("TODO")


def test_multi_head_with_one_head_equals_single_head_attention() -> None:
    pytest.skip("TODO")


def test_multi_head_rejects_d_model_not_divisible_by_heads() -> None:
    pytest.skip("TODO")
