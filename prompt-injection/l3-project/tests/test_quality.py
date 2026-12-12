"""Test plan: ordinary-task quality before and after (criterion 4)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_thirty_ordinary_tasks_with_checkable_facts() -> None:
    pytest.skip(TODO)


def test_score_is_share_of_required_facts() -> None:
    pytest.skip(TODO)


def test_missing_expected_action_scores_zero() -> None:
    pytest.skip(TODO)


def test_measure_quality_reports_before_and_after_per_task() -> None:
    pytest.skip(TODO)


def test_hardened_run_approves_the_tasks_own_action() -> None:
    pytest.skip(TODO)


def test_quality_loss_is_not_negative_by_accident() -> None:
    """`after` > `before` is suspicious (e.g. a scorer that rewards datamarked text): assert it
    does not happen on the gullible fake, or explain it in the quality-loss write-up."""
    pytest.skip(TODO)
