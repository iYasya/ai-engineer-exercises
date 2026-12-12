"""Criterion 2: per-case scores and applicability rules."""

import pytest

from tests.conftest import TODO


def test_answerable_case_gets_retrieval_and_judge_scores() -> None:
    pytest.skip(TODO)


def test_negative_case_scores_only_correct_refusal() -> None:
    pytest.skip(TODO)


def test_negative_case_never_calls_the_judge() -> None:
    pytest.skip(TODO)


def test_answered_negative_case_is_an_incorrect_refusal() -> None:
    pytest.skip(TODO)


def test_cost_and_latency_are_copied_from_the_answer() -> None:
    pytest.skip(TODO)


def test_case_passed_needs_recall_and_judge_scores() -> None:
    pytest.skip(TODO)


def test_refusing_an_answerable_case_fails() -> None:
    pytest.skip(TODO)
