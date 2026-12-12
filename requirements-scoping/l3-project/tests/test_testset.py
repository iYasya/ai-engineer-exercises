"""Test plan for `poc_scoping.testset`. Every test is skipped until you write it."""

from __future__ import annotations

import pytest


def test_loads_sample_test_set() -> None:
    """Use the sample_test_set_path fixture."""
    pytest.skip("TODO")


def test_agreed_test_set_has_at_least_50_labelled_emails() -> None:
    """Your `data/test_set.jsonl`: 50+ items with unique ids and an `expected` order each."""
    pytest.skip("TODO")


def test_blank_lines_are_skipped() -> None:
    pytest.skip("TODO")


def test_invalid_json_reports_line_number() -> None:
    pytest.skip("TODO")


def test_duplicate_ids_raise() -> None:
    pytest.skip("TODO")


def test_missing_file_raises() -> None:
    pytest.skip("TODO")
