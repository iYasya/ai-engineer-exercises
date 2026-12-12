"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_load_config_parses_example_shape() -> None:
    pytest.skip(TODO)


def test_load_config_rejects_unknown_field() -> None:
    pytest.skip(TODO)


def test_load_config_rejects_missing_hyperparameter() -> None:
    pytest.skip(TODO)


def test_load_config_missing_file_raises() -> None:
    pytest.skip(TODO)


def test_build_examples_fills_every_placeholder_and_records_it_as_gold() -> None:
    pytest.skip(TODO)


def test_build_examples_is_reproducible_for_a_seed() -> None:
    pytest.skip(TODO)


def test_load_examples_reads_jsonl_and_skips_blank_lines() -> None:
    pytest.skip(TODO)


def test_load_examples_reports_line_number_of_bad_line() -> None:
    pytest.skip(TODO)


def test_build_prompt_is_identical_for_base_and_tuned_apart_from_shots() -> None:
    pytest.skip(TODO)


def test_to_sft_record_uses_canonical_json_assistant_message() -> None:
    pytest.skip(TODO)
