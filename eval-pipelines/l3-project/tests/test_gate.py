"""Criterion 4: the gate fails on regressions beyond the noise margin."""

import pytest

from tests.conftest import TODO


def test_passes_when_nothing_changed() -> None:
    pytest.skip(TODO)


def test_fails_below_absolute_floor() -> None:
    pytest.skip(TODO)


def test_fails_on_drop_beyond_noise_margin() -> None:
    pytest.skip(TODO)


def test_passes_on_drop_within_noise_margin() -> None:
    pytest.skip(TODO)


def test_improvement_never_fails() -> None:
    pytest.skip(TODO)


def test_cost_or_latency_increase_beyond_margin_fails() -> None:
    """For lower-is-better metrics a positive delta is the regression; a drop is an improvement."""
    pytest.skip(TODO)


def test_fails_above_ceiling() -> None:
    pytest.skip(TODO)


def test_interval_that_includes_zero_does_not_fail_a_drop() -> None:
    pytest.skip(TODO)


def test_dataset_mismatch_always_fails() -> None:
    pytest.skip(TODO)


def test_reasons_name_metric_value_and_threshold() -> None:
    pytest.skip(TODO)


def test_cli_exit_code_is_1_on_failure_and_0_on_success() -> None:
    pytest.skip(TODO)


def test_cli_appends_report_to_github_step_summary() -> None:
    pytest.skip(TODO)


def test_deliberately_broken_prompt_fails_the_gate() -> None:
    pytest.skip(TODO)
