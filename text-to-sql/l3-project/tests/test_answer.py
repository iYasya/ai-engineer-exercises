"""Service behaviour with a scripted model client and a fake executor, no database."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_answer_contains_sql_rows_and_explanation() -> None:
    pytest.skip(TODO)


def test_ambiguous_question_returns_clarification_without_executing() -> None:
    pytest.skip(TODO)


def test_prompt_contains_linked_tables_and_few_shot_examples_only() -> None:
    pytest.skip(TODO)


def test_guard_violation_is_sent_back_and_retried() -> None:
    pytest.skip(TODO)


def test_execution_error_text_is_sent_back_up_to_two_retries() -> None:
    pytest.skip(TODO)


def test_error_raised_after_retries_exhausted() -> None:
    pytest.skip(TODO)


def test_result_rows_are_not_treated_as_instructions() -> None:
    pytest.skip(TODO)


def test_answer_model_round_trips_through_json() -> None:
    pytest.skip(TODO)
