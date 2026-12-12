"""Attention in NumPy. Shapes: `T` tokens, `d` head size, `H` heads, `D = H * d` model size."""

from __future__ import annotations

import numpy as np
from numpy.typing import NDArray

Array = NDArray[np.float64]


def softmax(x: Array, axis: int = -1) -> Array:
    """Numerically stable softmax along `axis`.

    Must not overflow for large inputs (e.g. 1000.0) and must handle `-inf` entries
    (they get weight 0). Each slice along `axis` sums to 1.
    """
    raise NotImplementedError


def causal_mask(t: int) -> NDArray[np.bool_]:
    """`(t, t)` boolean mask, True where position i may attend to position j (j <= i)."""
    raise NotImplementedError


def scaled_dot_product_attention(
    q: Array, k: Array, v: Array, mask: NDArray[np.bool_] | None = None
) -> tuple[Array, Array]:
    """`softmax(q @ k.T / sqrt(d)) @ v` for `q, k, v` of shape `(T, d)`.

    Where `mask` is False the score is set to `-inf` before softmax. Returns
    `(output, weights)`: output `(T, d)`, weights `(T, T)` with every row summing to 1.
    Raises ValueError if the shapes of q, k, v or mask do not match.
    """
    raise NotImplementedError


def multi_head_attention(
    x: Array,
    w_qkv: Array,
    b_qkv: Array,
    w_out: Array,
    b_out: Array,
    n_heads: int,
    causal: bool = True,
) -> Array:
    """Multi-head self-attention over `x` of shape `(T, D)`.

    `w_qkv` is `(D, 3D)` with q, k, v concatenated (the GPT-2 `c_attn` layout), `w_out` is
    `(D, D)`. Split into `n_heads` heads, run `scaled_dot_product_attention` per head (with the
    causal mask when `causal`), concatenate, apply the output projection. Returns `(T, D)`.
    Raises ValueError if `D` is not divisible by `n_heads`.
    """
    raise NotImplementedError
