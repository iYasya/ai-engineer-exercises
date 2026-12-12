"""Test plan: code-based checks. Each test is skipped until written."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_exact_match_ignores_case_and_whitespace() -> None:
    pytest.skip(TODO)


def test_exact_match_of_none_is_zero() -> None:
    pytest.skip(TODO)


def test_token_f1_partial_overlap() -> None:
    pytest.skip(TODO)


def test_token_f1_both_empty_is_one_and_one_empty_is_zero() -> None:
    pytest.skip(TODO)


def test_schema_valid_accepts_good_label_json() -> None:
    pytest.skip(TODO)


def test_schema_valid_rejects_bad_enum_extra_key_and_non_json() -> None:
    pytest.skip(TODO)


def test_forbidden_phrase_matches_whole_words_only() -> None:
    pytest.skip(TODO)


def test_forbidden_phrase_is_case_insensitive() -> None:
    pytest.skip(TODO)


def test_category_and_priority_metrics_are_independent() -> None:
    pytest.skip(TODO)


def test_unparsable_prediction_scores_zero_on_every_label_metric() -> None:
    pytest.skip(TODO)
