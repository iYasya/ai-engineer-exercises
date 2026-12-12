"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_cli_prints_weights_kv_headroom_and_min_tp_for_mha() -> None:
    pytest.skip(TODO)


def test_cli_prints_smaller_kv_cache_for_gqa() -> None:
    pytest.skip(TODO)


def test_cli_exit_code_1_when_model_does_not_fit() -> None:
    pytest.skip(TODO)


def test_cli_exit_code_2_on_bad_input() -> None:
    pytest.skip(TODO)
