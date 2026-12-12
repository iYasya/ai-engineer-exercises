"""Eval file format and execution-accuracy runner, with fake generate and run callables."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_load_eval_set_parses_example_file() -> None:
    pytest.skip(TODO)


def test_duplicate_ids_and_malformed_lines_raise() -> None:
    pytest.skip(TODO)


def test_rows_match_ignores_order_when_unordered() -> None:
    pytest.skip(TODO)


def test_rows_match_respects_order_when_ordered() -> None:
    pytest.skip(TODO)


def test_rows_match_compares_multisets_not_sets() -> None:
    pytest.skip(TODO)


def test_rows_match_handles_decimal_float_and_none() -> None:
    pytest.skip(TODO)


def test_report_accuracy_per_difficulty_category() -> None:
    pytest.skip(TODO)


def test_report_table_has_category_questions_and_execution_accuracy() -> None:
    """`category | questions | execution_accuracy`, one row per difficulty category."""
    pytest.skip(TODO)


def test_generated_query_error_counts_as_incorrect_not_crash() -> None:
    pytest.skip(TODO)


def test_ambiguous_case_correct_only_on_clarification() -> None:
    pytest.skip(TODO)
