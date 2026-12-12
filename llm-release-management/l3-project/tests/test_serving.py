"""Test plan: serving with a bundle id in every trace (criteria 1 and 2).

Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_every_record_carries_the_bundle_id_used_for_the_call() -> None:
    pytest.skip(TODO)


def test_error_is_recorded_and_reraised() -> None:
    pytest.skip(TODO)


def test_cost_is_computed_from_tokens_and_model_price() -> None:
    pytest.skip(TODO)


def test_same_user_gets_same_bundle_across_calls() -> None:
    pytest.skip(TODO)


def test_shadow_failure_never_affects_the_primary_reply() -> None:
    pytest.skip(TODO)


@pytest.mark.live
async def test_anthropic_client_returns_text_and_token_counts() -> None:
    """Calls the real API with ANTHROPIC_API_KEY; deselected by default."""
    pytest.skip(TODO)
