"""Test plan: paired comparison of two runs. Each test is skipped until written."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_comparison_is_paired_on_case_id_not_on_position() -> None:
    pytest.skip(TODO)


def test_regressions_and_improvements_are_listed_by_id() -> None:
    pytest.skip(TODO)


def test_runs_on_different_dataset_versions_are_rejected() -> None:
    pytest.skip(TODO)


def test_runs_covering_different_cases_are_rejected() -> None:
    pytest.skip(TODO)


def test_unparsable_predictions_count_as_failures() -> None:
    pytest.skip(TODO)


def test_clearly_better_run_is_significant() -> None:
    pytest.skip(TODO)


def test_rendered_comparison_lists_every_metric() -> None:
    pytest.skip(TODO)
