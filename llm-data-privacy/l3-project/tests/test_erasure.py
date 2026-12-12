"""Criterion 4: erasure endpoint across all stores with an audit entry."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_erase_removes_rows_embeddings_cache_and_provider_objects() -> None:
    pytest.skip(TODO)


def test_after_erasure_no_store_returns_the_users_data() -> None:
    pytest.skip(TODO)


def test_other_users_data_is_untouched() -> None:
    pytest.skip(TODO)


def test_audit_entry_has_counts_and_no_user_data() -> None:
    pytest.skip(TODO)


def test_failing_store_does_not_stop_the_others() -> None:
    pytest.skip(TODO)


def test_failing_store_raises_and_writes_no_erased_audit_entry() -> None:
    pytest.skip(TODO)


def test_retry_after_partial_failure_completes_erasure() -> None:
    pytest.skip(TODO)


def test_erasing_unknown_user_is_a_safe_noop() -> None:
    pytest.skip(TODO)


def test_endpoint_returns_report_with_counts_only() -> None:
    pytest.skip(TODO)


def test_endpoint_returns_5xx_when_a_store_failed() -> None:
    pytest.skip(TODO)


def test_endpoint_requires_authorisation() -> None:
    pytest.skip(TODO)


@pytest.mark.integration
def test_pgvector_index_deletes_the_users_embeddings_and_chunks() -> None:
    """Needs `docker compose up -d`; `PgVectorIndex.delete_user`, then `count_for_user == 0`."""
    pytest.skip(TODO)


@pytest.mark.integration
def test_anthropic_file_storage_deletes_owned_files_and_tolerates_404() -> None:
    """Needs `docker compose up -d` for `provider_files`; the `AsyncAnthropic` client gets a
    mocked HTTP transport (no network) that answers one file with 404."""
    pytest.skip(TODO)
