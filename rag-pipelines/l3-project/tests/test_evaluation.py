"""Test plan: eval set and report (criterion 5)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_load_cases_reads_jsonl() -> None:
    pytest.skip(TODO)


def test_load_cases_reports_line_number_of_malformed_row() -> None:
    pytest.skip(TODO)


def test_eval_set_has_50_plus_questions_and_10_plus_unanswerable() -> None:
    """Checks `eval/questions.jsonl` once you have filled it."""
    pytest.skip(TODO)


def test_summarise_computes_correctness_faithfulness_and_refusal_rate() -> None:
    pytest.skip(TODO)


def test_summarise_gives_nan_for_empty_denominator() -> None:
    pytest.skip(TODO)


async def test_run_eval_collects_the_worst_questions() -> None:
    pytest.skip(TODO)


async def test_judge_rejects_answer_not_supported_by_context() -> None:
    """`AnthropicJudge` with a mocked `client.messages.parse`, or `live` with a real key."""
    pytest.skip(TODO)
