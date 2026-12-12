"""Memory arithmetic. Pure functions, no GPU and no torch needed."""

from __future__ import annotations

from gpu_fit.models import Dtype, FitReport, FitRequest, ModelConfig


def weights_bytes(num_params: int, dtype: Dtype) -> int:
    """Bytes for the weights alone: `num_params * dtype.bytes_per_element`, rounded up."""
    raise NotImplementedError


def kv_cache_bytes_per_token(model: ModelConfig, dtype: Dtype) -> int:
    """K and V for every layer, for one token: `2 * layers * kv_heads * head_dim * bytes`.

    Uses `num_key_value_heads`, so GQA models are smaller than MHA ones with the same width.
    """
    raise NotImplementedError


def kv_cache_bytes(model: ModelConfig, dtype: Dtype, context_length: int, concurrency: int) -> int:
    """Per-token size times `context_length * concurrency`.

    Raises `ValueError` if `context_length` exceeds `model.max_position_embeddings` or either
    argument is below 1.
    """
    raise NotImplementedError


def max_concurrent_sequences(
    model: ModelConfig,
    gpu_vram_bytes: int,
    weight_dtype: Dtype,
    kv_dtype: Dtype,
    context_length: int,
    headroom_fraction: float,
) -> int:
    """How many sequences of `context_length` fit after weights and headroom (0 if weights alone
    do not fit)."""
    raise NotImplementedError


def min_tensor_parallel(request: FitRequest, *, max_tp: int = 8) -> int | None:
    """Smallest TP degree whose per-GPU total fits in VRAM, or None if none up to `max_tp` does.

    Weights and KV cache are sharded across ranks; KV heads shard only up to
    `num_key_value_heads` (beyond that they are replicated), and the degree must divide the
    attention heads. Headroom is per GPU.
    """
    raise NotImplementedError


def build_report(
    request: FitRequest, *, max_tp: int = 8, tensor_parallel: int | None = None
) -> FitReport:
    """Assemble the full `FitReport` for `request`, with per-GPU sizes.

    With `tensor_parallel=None` the sizes are at the minimum tensor-parallel degree (or at 1 when
    nothing fits, with `fits=False`). With an explicit degree the sizes and `fits` are at that
    degree (KV heads replicated beyond `num_key_value_heads`), and `min_tensor_parallel` is still
    the minimum. `ValueError` when an explicit degree is below 1 or does not divide the attention
    heads."""
    raise NotImplementedError
