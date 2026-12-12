"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_seed_predictions_two_versions_eight_weeks_80pct_labelled() -> None:
    """`seed_predictions` into `InMemoryStore`: 10k rows, both versions in every week, ~80%
    labelled, deterministic for a seed."""
    pytest.skip(TODO)
