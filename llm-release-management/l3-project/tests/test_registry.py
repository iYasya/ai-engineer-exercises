"""Test plan: versioned bundles, labels, cache and fallback (criterion 1).

Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_bundle_id_is_deterministic_and_order_independent() -> None:
    pytest.skip(TODO)


def test_bundle_id_changes_when_any_field_changes() -> None:
    pytest.skip(TODO)


def test_publish_prompt_increments_version_and_never_edits_old_one() -> None:
    pytest.skip(TODO)


def test_identical_bundle_publish_returns_existing() -> None:
    pytest.skip(TODO)


def test_label_moves_between_bundles_and_keeps_history() -> None:
    pytest.skip(TODO)


def test_unknown_bundle_or_label_raises_keyerror() -> None:
    pytest.skip(TODO)


def test_cache_serves_within_ttl_and_refetches_after() -> None:
    pytest.skip(TODO)


def test_registry_down_returns_last_known_bundle_even_if_stale() -> None:
    pytest.skip(TODO)


def test_registry_down_with_empty_cache_raises() -> None:
    pytest.skip(TODO)


def test_production_and_staging_labels_are_independent() -> None:
    pytest.skip(TODO)


@pytest.mark.integration
def test_postgres_registry_keeps_versions_immutable_and_labels_movable() -> None:
    """Needs a PostgreSQL instance (your own docker compose); deselected by default."""
    pytest.skip(TODO)
