"""Test plan: model routing policy. Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_short_prompt_routes_to_small_model() -> None:
    pytest.skip(TODO)


def test_long_prompt_routes_to_large_model() -> None:
    pytest.skip(TODO)


def test_free_plan_never_gets_a_model_outside_allowed_models() -> None:
    pytest.skip(TODO)


def test_disallowed_fallbacks_are_dropped() -> None:
    pytest.skip(TODO)


def test_nothing_allowed_raises_model_not_allowed() -> None:
    pytest.skip(TODO)


def test_route_reason_explains_the_decision() -> None:
    pytest.skip(TODO)
