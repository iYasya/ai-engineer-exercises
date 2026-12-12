"""Test plan: step 2a, the daily review queue."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_queue_has_n_random_plus_all_negative_plus_all_guardrail() -> None:
    pytest.skip(TODO)


def test_trace_matching_several_reasons_appears_once_with_all_reasons() -> None:
    pytest.skip(TODO)


def test_random_pick_is_not_a_duplicate_of_a_forced_one() -> None:
    pytest.skip(TODO)


def test_fewer_traces_than_n_random_does_not_fail() -> None:
    pytest.skip(TODO)


def test_same_seed_gives_same_queue() -> None:
    pytest.skip(TODO)


def test_rerunning_the_same_day_does_not_duplicate_items() -> None:
    pytest.skip(TODO)


def test_positive_feedback_alone_does_not_force_inclusion() -> None:
    pytest.skip(TODO)
