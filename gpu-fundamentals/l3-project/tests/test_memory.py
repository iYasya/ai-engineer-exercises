"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_weights_bytes_for_each_dtype() -> None:
    """7B params: fp32 28 GB, bf16 14 GB, int8 7 GB, int4 3.5 GB."""
    pytest.skip(TODO)


def test_kv_per_token_mha_uses_all_heads() -> None:
    """MHA: kv_heads == attention heads."""
    pytest.skip(TODO)


def test_kv_per_token_gqa_is_smaller_by_head_ratio() -> None:
    """32 heads vs 8 KV heads gives a 4x smaller cache."""
    pytest.skip(TODO)


def test_kv_cache_scales_with_context_and_concurrency() -> None:
    pytest.skip(TODO)


def test_context_above_max_position_embeddings_raises() -> None:
    pytest.skip(TODO)


def test_max_concurrent_sequences_for_24gb_and_80gb() -> None:
    pytest.skip(TODO)


def test_max_concurrent_sequences_zero_when_weights_do_not_fit() -> None:
    pytest.skip(TODO)


def test_min_tensor_parallel_is_one_when_it_fits() -> None:
    pytest.skip(TODO)


def test_min_tensor_parallel_grows_when_weights_exceed_one_gpu() -> None:
    pytest.skip(TODO)


def test_tensor_parallel_degree_must_divide_attention_heads() -> None:
    pytest.skip(TODO)


def test_kv_heads_are_not_sharded_beyond_their_count() -> None:
    """GQA with 8 KV heads: `build_report(..., tensor_parallel=16)` keeps 1 KV head per GPU,
    so its KV cache equals the one at TP=8."""
    pytest.skip(TODO)


def test_min_tensor_parallel_none_when_nothing_fits() -> None:
    pytest.skip(TODO)


def test_report_includes_headroom_and_total() -> None:
    pytest.skip(TODO)


def test_report_at_explicit_degree_rejects_degree_not_dividing_heads() -> None:
    pytest.skip(TODO)
