"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


def test_at_least_20_scenarios_with_unique_names() -> None:
    """Criterion 4."""
    pytest.skip(TODO)


def test_scenarios_cover_happy_slot_taken_cancel_interrupt_silence() -> None:
    pytest.skip(TODO)


def test_scenario_passes_on_expected_final_bookings() -> None:
    pytest.skip(TODO)


def test_scenario_fails_when_booking_missing_or_extra() -> None:
    pytest.skip(TODO)


def test_success_ignores_agent_wording() -> None:
    pytest.skip(TODO)


def test_all_scenarios_pass_with_fakes() -> None:
    pytest.skip(TODO)
