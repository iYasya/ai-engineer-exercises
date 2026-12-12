"""Criterion 1: a versioned dataset of 100 questions with negatives."""

import pytest

from tests.conftest import TODO


def test_version_is_independent_of_case_order() -> None:
    pytest.skip(TODO)


def test_version_changes_when_any_field_changes() -> None:
    pytest.skip(TODO)


def test_load_reads_jsonl_and_sets_version() -> None:
    pytest.skip(TODO)


def test_load_reports_line_number_of_invalid_line() -> None:
    pytest.skip(TODO)


def test_validate_accepts_a_good_dataset() -> None:
    pytest.skip(TODO)


def test_validate_flags_duplicate_ids() -> None:
    pytest.skip(TODO)


def test_validate_flags_fewer_than_100_cases() -> None:
    pytest.skip(TODO)


def test_validate_flags_answerable_case_without_sources() -> None:
    pytest.skip(TODO)


def test_validate_flags_negative_case_with_sources() -> None:
    pytest.skip(TODO)


def test_validate_flags_fewer_than_15_negative_cases() -> None:
    pytest.skip(TODO)


def test_smoke_is_deterministic_for_a_seed() -> None:
    pytest.skip(TODO)


def test_smoke_keeps_negative_share() -> None:
    pytest.skip(TODO)


def test_smoke_returns_everything_for_a_small_dataset() -> None:
    pytest.skip(TODO)
