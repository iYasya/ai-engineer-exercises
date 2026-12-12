"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


@pytest.mark.gpu
def test_lm_eval_runner_returns_score_for_small_task() -> None:
    pytest.skip(TODO)
