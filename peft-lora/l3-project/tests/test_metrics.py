"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_parse_output_accepts_plain_and_fenced_json() -> None:
    pytest.skip(TODO)


def test_parse_output_rejects_non_object_and_non_string_values() -> None:
    pytest.skip(TODO)


def test_score_example_perfect_match() -> None:
    pytest.skip(TODO)


def test_score_example_wrong_value_lowers_precision_and_recall() -> None:
    pytest.skip(TODO)


def test_score_example_extra_field_lowers_precision() -> None:
    pytest.skip(TODO)


def test_score_example_null_gold_null_prediction_is_correct() -> None:
    pytest.skip(TODO)


def test_score_example_invalid_json_scores_zero() -> None:
    pytest.skip(TODO)


def test_aggregate_means_and_rejects_empty() -> None:
    pytest.skip(TODO)
