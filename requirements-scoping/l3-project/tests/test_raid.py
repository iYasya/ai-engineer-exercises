"""Test plan for `poc_scoping.raid`. Every test is skipped until you write it."""

from __future__ import annotations

import pytest


def test_raid_log_has_at_least_8_entries_with_owners() -> None:
    """`load_raid_log("data/raid_log.json")`: 8+ items, every one with a non-empty owner."""
    pytest.skip("TODO")


def test_duplicate_id_raises() -> None:
    pytest.skip("TODO")


def test_risk_requires_probability_and_impact() -> None:
    pytest.skip("TODO")


def test_open_items_excludes_closed_and_filters_by_kind() -> None:
    pytest.skip("TODO")


def test_overdue_lists_open_items_past_due() -> None:
    pytest.skip("TODO")


def test_top_risks_orders_by_probability_times_impact() -> None:
    pytest.skip("TODO")


def test_set_status_unknown_id_raises_key_error() -> None:
    pytest.skip("TODO")
