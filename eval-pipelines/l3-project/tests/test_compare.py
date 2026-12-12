"""Criterion 4: comparison of two RAG versions."""

import pytest

from tests.conftest import TODO


def test_deltas_are_candidate_minus_baseline() -> None:
    pytest.skip(TODO)


def test_intervals_come_from_paired_per_case_differences() -> None:
    pytest.skip(TODO)


def test_lists_cases_that_broke() -> None:
    pytest.skip(TODO)


def test_lists_cases_that_were_fixed() -> None:
    pytest.skip(TODO)


def test_error_cases_are_excluded_from_the_comparison() -> None:
    pytest.skip(TODO)


def test_cases_present_in_one_run_are_reported() -> None:
    pytest.skip(TODO)


def test_dataset_mismatch_is_flagged() -> None:
    pytest.skip(TODO)


def test_markdown_has_version_table_metric_table_and_broken_cases() -> None:
    pytest.skip(TODO)


def test_broken_cases_link_to_their_traces() -> None:
    pytest.skip(TODO)
