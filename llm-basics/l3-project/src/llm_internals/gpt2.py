"""A pre-LayerNorm decoder-only transformer with GPT-2's layout."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray

from llm_internals.attention import Array


@dataclass(frozen=True)
class Gpt2Config:
    n_layers: int = 12
    n_heads: int = 12
    d_model: int = 768
    n_positions: int = 1024
    vocab_size: int = 50257
    layer_norm_eps: float = 1e-5


@dataclass(frozen=True)
class BlockWeights:
    ln1_gain: Array
    ln1_bias: Array
    attn_qkv_w: Array
    attn_qkv_b: Array
    attn_out_w: Array
    attn_out_b: Array
    ln2_gain: Array
    ln2_bias: Array
    mlp_fc_w: Array
    mlp_fc_b: Array
    mlp_proj_w: Array
    mlp_proj_b: Array


@dataclass(frozen=True)
class Gpt2Weights:
    token_embedding: Array  # (vocab, D); also the output projection (tied weights)
    position_embedding: Array  # (n_positions, D)
    blocks: list[BlockWeights]
    final_ln_gain: Array
    final_ln_bias: Array


def decoder_block(x: Array, w: BlockWeights, config: Gpt2Config) -> Array:
    """`x + attn(ln1(x))`, then `x + mlp(ln2(x))`. `(T, D) -> (T, D)`."""
    raise NotImplementedError


def gpt2_forward(token_ids: NDArray[np.int64], weights: Gpt2Weights, config: Gpt2Config) -> Array:
    """Logits `(T, vocab_size)` for `token_ids` of shape `(T,)`.

    Token + position embeddings, the blocks, the final layer norm, then a projection onto the
    transposed token embedding. Raises ValueError if `T > config.n_positions` or if an id is
    outside the vocabulary.
    """
    raise NotImplementedError
