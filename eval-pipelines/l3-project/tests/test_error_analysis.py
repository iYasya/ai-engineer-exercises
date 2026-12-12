"""Criterion 5: classify the causes of failed cases."""

import pytest

from tests.conftest import TODO


def test_refusing_an_answerable_case_is_refusal() -> None:
    pytest.skip(TODO)


def test_answering_a_negative_case_is_refusal() -> None:
    pytest.skip(TODO)


def test_missing_relevant_source_is_retrieval() -> None:
    pytest.skip(TODO)


def test_source_retrieved_without_the_answer_is_chunking() -> None:
    pytest.skip(TODO)


def test_good_context_wrong_answer_is_generation() -> None:
    pytest.skip(TODO)


def test_summary_counts_only_failed_cases() -> None:
    pytest.skip(TODO)


def test_summary_ignores_error_cases() -> None:
    pytest.skip(TODO)
