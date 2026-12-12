"""Test plan: fail-open and fail-closed on classifier timeout (criterion 4)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_timeout_with_fail_open_allows_and_marks_timed_out() -> None:
    pytest.skip(TODO)


def test_timeout_with_fail_closed_blocks_and_marks_timed_out() -> None:
    pytest.skip(TODO)


def test_classifier_exception_follows_the_fail_mode_and_marks_errored() -> None:
    pytest.skip(TODO)


def test_timed_out_decision_has_no_score_and_is_logged() -> None:
    pytest.skip(TODO)


def test_fail_modes_are_independent_per_rail_on_one_route() -> None:
    pytest.skip(TODO)


def test_cancellation_is_not_swallowed_by_the_fail_mode() -> None:
    pytest.skip(TODO)
