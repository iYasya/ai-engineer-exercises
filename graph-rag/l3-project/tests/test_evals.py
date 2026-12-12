"""Test plan: Eval set, judge, calibration. Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_load_eval_set_rejects_bad_rows_and_duplicate_ids() -> None:
    pytest.skip(TODO)


def test_eval_set_has_60_plus_questions_and_20_plus_per_kind() -> None:
    pytest.skip(TODO)


def test_judge_parses_verdict_and_rationale() -> None:
    pytest.skip(TODO)


def test_calibration_computes_agreement_and_kappa() -> None:
    pytest.skip(TODO)


def test_calibration_without_common_ids_raises() -> None:
    pytest.skip(TODO)


def test_calibration_needs_30_labelled_answers() -> None:
    """29 common ids raise `ValueError`; 30 pass."""
    pytest.skip(TODO)


def test_run_eval_covers_every_question_in_every_mode() -> None:
    pytest.skip(TODO)


def test_failing_mode_call_counts_as_incorrect() -> None:
    pytest.skip(TODO)


def test_accuracy_table_groups_by_mode_and_kind() -> None:
    pytest.skip(TODO)
