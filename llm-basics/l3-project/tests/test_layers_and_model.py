"""Test plan for layers, the decoder block and the forward pass (random tiny weights)."""

from __future__ import annotations

import pytest


def test_layer_norm_has_zero_mean_and_unit_variance() -> None:
    pytest.skip("TODO")


def test_layer_norm_applies_gain_and_bias() -> None:
    pytest.skip("TODO")


def test_gelu_known_values() -> None:
    """gelu(0) == 0, large positive ~ identity, large negative ~ 0."""
    pytest.skip("TODO")


def test_mlp_preserves_shape() -> None:
    pytest.skip("TODO")


def test_decoder_block_preserves_shape_and_uses_residuals() -> None:
    """With zeroed attention and MLP output weights the block returns its input."""
    pytest.skip("TODO")


def test_forward_returns_logits_of_shape_t_by_vocab(tiny_weights: object) -> None:
    pytest.skip("TODO")


def test_forward_is_causal_across_the_whole_model() -> None:
    """Logits at position i are unchanged when tokens after i change."""
    pytest.skip("TODO")


def test_forward_rejects_sequence_longer_than_n_positions() -> None:
    pytest.skip("TODO")


def test_forward_rejects_token_id_outside_vocabulary() -> None:
    pytest.skip("TODO")


@pytest.mark.reference
def test_logits_match_transformers_gpt2() -> None:
    """Load GPT-2 via `load_gpt2_weights` and via `transformers` (import it with importlib so
    mypy stays clean without the extra), run the same prompt, and `np.testing.assert_allclose`
    the logits with an explicit float tolerance (try atol around 1e-4 on float32 reference).
    Downloads weights; run `uv sync --extra reference && uv run pytest -m reference`."""
    pytest.skip("TODO")
