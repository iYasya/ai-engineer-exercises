"""Test plan: Real model (live). Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

pytestmark = pytest.mark.live

TODO = "not written yet"


def test_live_extraction_on_five_documents_matches_manual_labels() -> None:
    pytest.skip(TODO)


def test_live_judge_agrees_with_manual_labels() -> None:
    pytest.skip(TODO)
