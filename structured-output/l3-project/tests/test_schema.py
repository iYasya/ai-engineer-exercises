"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_json_schema_marks_missing_fields_nullable() -> None:
    pytest.skip(TODO)


def test_document_type_rejects_unknown_value() -> None:
    pytest.skip(TODO)


@pytest.mark.parametrize(
    "case", ["items_match_total", "items_differ", "mixed_currencies", "no_total", "no_items"]
)
def test_check_total(case: str) -> None:
    pytest.skip(TODO)


def test_cost_uses_price_table() -> None:
    pytest.skip(TODO)


def test_cost_unknown_model_raises() -> None:
    pytest.skip(TODO)
