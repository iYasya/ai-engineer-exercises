"""Test plan: Real model (live). Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

pytestmark = pytest.mark.live

TODO = "not written yet"


def test_live_schema_bound_extraction_smoke() -> None:
    """Five documents through `claude-haiku-5-5`: the output validates against the schema and
    contains entities and relations. No precision claim."""
    pytest.skip(TODO)


def test_live_judge_agrees_with_manual_labels() -> None:
    pytest.skip(TODO)
