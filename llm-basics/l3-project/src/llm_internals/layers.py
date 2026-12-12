"""The small layers around attention."""

from __future__ import annotations

from llm_internals.attention import Array


def layer_norm(x: Array, gain: Array, bias: Array, eps: float = 1e-5) -> Array:
    """Normalize the last axis to zero mean and unit variance, then `gain * x + bias`."""
    raise NotImplementedError


def gelu(x: Array) -> Array:
    """GPT-2's tanh approximation of GELU (`gelu_new` in `transformers`)."""
    raise NotImplementedError


def linear(x: Array, weight: Array, bias: Array) -> Array:
    """`x @ weight + bias`, with `weight` shaped `(in, out)` as in GPT-2's Conv1D."""
    raise NotImplementedError


def mlp(x: Array, w_fc: Array, b_fc: Array, w_proj: Array, b_proj: Array) -> Array:
    """Position-wise feed-forward: `linear -> gelu -> linear`, `(T, D) -> (T, D)`."""
    raise NotImplementedError
