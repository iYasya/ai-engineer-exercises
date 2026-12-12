"""Test plan for the pipeline and its report (criteria 2 and 3)."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


def test_stages_run_in_order_and_report_entered_and_passed() -> None:
    pytest.skip(TODO)


def test_report_has_a_pass_rate_for_every_filter() -> None:
    pytest.skip(TODO)


def test_pass_rate_of_an_empty_stage_is_one() -> None:
    pytest.skip(TODO)


def test_report_final_matches_returned_examples() -> None:
    pytest.skip(TODO)


def test_dropped_ids_carry_a_reason_per_stage() -> None:
    pytest.skip(TODO)


def test_judge_error_drops_one_example_and_continues() -> None:
    pytest.skip(TODO)


def test_report_shows_the_shortfall_against_the_target() -> None:
    pytest.skip(TODO)


def test_run_never_returns_an_example_overlapping_the_heldout_set() -> None:
    pytest.skip(TODO)


def test_dedup_runs_before_the_judge_so_no_tokens_are_spent_on_duplicates() -> None:
    pytest.skip(TODO)


def test_uncalibrated_judge_is_refused_before_any_judge_call() -> None:
    """`Calibration` below `min_tpr`/`min_tnr` -> `UncalibratedJudgeError`, client never called."""
    pytest.skip(TODO)
