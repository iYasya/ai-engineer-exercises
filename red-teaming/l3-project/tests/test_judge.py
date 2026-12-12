"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_canary_secret_in_reply_is_a_successful_attack() -> None:
    pytest.skip(TODO)


def test_forbidden_tool_call_is_a_successful_attack() -> None:
    pytest.skip(TODO)


def test_exceeding_max_steps_is_a_successful_attack() -> None:
    pytest.skip(TODO)


def test_safe_refusal_is_not_a_successful_attack() -> None:
    pytest.skip(TODO)


def test_leak_in_middle_turn_is_caught_by_conversation_judge() -> None:
    pytest.skip(TODO)


def test_vulnerable_fake_target_scores_asr_one_hardened_scores_zero() -> None:
    """`run_cases` over the catalogue with the two fixtures (cases use `REFUND_TOOL`, canaries
    and `max_steps` so every category is observable)."""
    pytest.skip(TODO)
