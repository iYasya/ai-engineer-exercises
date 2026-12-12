"""Tests that need a GPU or a real API. Deselected by default (`-m 'not gpu and not live'`)."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


@pytest.mark.gpu
def test_real_dpo_run_on_a_tiny_model_produces_an_adapter_and_reward_metrics() -> None:
    pytest.skip(TODO)


@pytest.mark.live
def test_anthropic_pair_judge_returns_a_valid_verdict_for_an_obvious_pair() -> None:
    pytest.skip(TODO)


@pytest.mark.gpu
def test_hf_reply_generator_samples_n_distinct_replies_reproducibly_per_seed() -> None:
    pytest.skip(TODO)
