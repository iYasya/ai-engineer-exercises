"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_loads_mha_config_with_equal_head_counts() -> None:
    pytest.skip(TODO)


def test_loads_gqa_config_with_fewer_kv_heads() -> None:
    pytest.skip(TODO)


def test_missing_num_key_value_heads_falls_back_to_mha() -> None:
    pytest.skip(TODO)


def test_head_dim_defaults_to_hidden_over_heads() -> None:
    pytest.skip(TODO)


def test_missing_required_field_raises_value_error() -> None:
    pytest.skip(TODO)


def test_missing_file_raises_file_not_found() -> None:
    pytest.skip(TODO)
