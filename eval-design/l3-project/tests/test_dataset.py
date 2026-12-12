"""Test plan: golden set loading and validation. Each test is skipped until written."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_loads_cases_and_takes_version_from_file_name() -> None:
    pytest.skip(TODO)


def test_malformed_row_names_file_and_line() -> None:
    pytest.skip(TODO)


def test_duplicate_ids_are_rejected() -> None:
    pytest.skip(TODO)


def test_file_name_without_version_is_rejected() -> None:
    pytest.skip(TODO)


def test_validation_flags_fewer_than_150_cases() -> None:
    pytest.skip(TODO)


def test_validation_flags_fewer_than_15_edge_cases() -> None:
    pytest.skip(TODO)


def test_validation_flags_missing_production_like_cases() -> None:
    pytest.skip(TODO)


def test_validation_flags_missing_category() -> None:
    pytest.skip(TODO)


def test_validation_flags_near_duplicate_inputs() -> None:
    pytest.skip(TODO)


def test_tag_counts_per_segment_difficulty_and_source() -> None:
    pytest.skip(TODO)


def test_leakage_check_finds_eval_input_copied_into_prompt() -> None:
    pytest.skip(TODO)


def test_shipped_golden_set_passes_validation() -> None:
    pytest.skip(TODO)
