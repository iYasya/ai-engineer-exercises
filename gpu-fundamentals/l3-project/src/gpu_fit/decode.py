"""Decode speed upper bound from memory bandwidth."""

from __future__ import annotations

from gpu_fit.models import FitRequest


def decode_tokens_per_s_upper_bound(request: FitRequest, *, tensor_parallel: int = 1) -> float:
    """Upper bound for one request: every token reads all weights (and its KV cache) once, so
    `bandwidth * tensor_parallel / bytes_read_per_token`.

    Document in the README what it ignores (kernel efficiency, interconnect cost, batching).
    Raises `ValueError` when bandwidth or the bytes read are not positive.
    """
    raise NotImplementedError
