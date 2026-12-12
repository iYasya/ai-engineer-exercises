"""Test plan: step 2b, the online judge, pass-rate report and alert."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_job_stores_a_verdict_per_trace() -> None:
    pytest.skip(TODO)


def test_already_judged_traces_are_skipped_for_the_same_judge_version() -> None:
    pytest.skip(TODO)


def test_new_judge_version_rejudges() -> None:
    pytest.skip(TODO)


def test_one_failing_call_does_not_abort_the_job() -> None:
    pytest.skip(TODO)


def test_concurrency_is_bounded() -> None:
    pytest.skip(TODO)


def test_pass_rate_is_per_day_and_prompt_version() -> None:
    pytest.skip(TODO)


def test_pass_rate_counts_only_the_given_judge_version() -> None:
    pytest.skip(TODO)


def test_groups_without_verdicts_are_omitted() -> None:
    pytest.skip(TODO)


def test_alert_fires_below_threshold() -> None:
    pytest.skip(TODO)


def test_alert_ignores_groups_below_min_judged() -> None:
    pytest.skip(TODO)
