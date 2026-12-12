"""Test plan for the calibrated judge filter (criterion 2)."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


def test_parse_verdict_accepts_bare_json_and_code_fence() -> None:
    pytest.skip(TODO)


def test_parse_verdict_rejects_invalid_replies() -> None:
    pytest.skip(TODO)


def test_judge_retries_once_then_raises() -> None:
    pytest.skip(TODO)


def test_calibrate_computes_tpr_and_tnr_against_human_labels() -> None:
    pytest.skip(TODO)


def test_calibrate_rejects_a_single_class_label_set() -> None:
    pytest.skip(TODO)


def test_calibration_meets_checks_both_thresholds() -> None:
    pytest.skip(TODO)


def test_calibration_threshold_defaults_are_0_8() -> None:
    """`meets()` with no arguments uses 0.8 / 0.8."""
    pytest.skip(TODO)


def test_calibrate_rejects_fewer_than_50_labels() -> None:
    pytest.skip(TODO)


def test_critique_comes_before_the_verdict_in_the_prompt() -> None:
    pytest.skip(TODO)
