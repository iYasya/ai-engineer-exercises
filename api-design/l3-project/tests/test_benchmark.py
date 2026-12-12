"""Test plan: the style comparison table (criterion 5)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_format_table_has_the_five_required_columns() -> None:
    """`style | p50_ms | p95_ms | request_bytes | response_bytes`, one row per style."""
    pytest.skip(TODO)


def test_run_style_classifies_the_requested_number_of_times_per_contract() -> None:
    """`llm.calls` equals `requests` for each of rest, grpc and graphql (fake LLM)."""
    pytest.skip(TODO)
