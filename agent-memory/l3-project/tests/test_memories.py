"""Criterion 3 (storage side) and 4: facts, conflicts, retrieval, isolation, forgetting."""

import pytest

pytestmark = pytest.mark.integration

TODO = "write this test"


def test_upsert_inserts_a_new_fact_with_source_thread_and_updated_at() -> None:
    """Stored record has source_thread_id and a fresh updated_at."""
    pytest.skip(TODO)


def test_same_key_updates_the_record_instead_of_duplicating() -> None:
    """Count rows per (user_id, key)."""
    pytest.skip(TODO)


def test_update_replaces_value_embedding_source_thread_and_timestamp() -> None:
    """Fields that must change on conflict."""
    pytest.skip(TODO)


def test_newer_preference_outranks_the_stale_one_in_search() -> None:
    """Same key cannot coexist, so also cover two near-duplicate keys with different dates."""
    pytest.skip(TODO)


def test_search_returns_at_most_top_5() -> None:
    """Seed more than 5 related memories."""
    pytest.skip(TODO)


def test_search_combines_similarity_recency_and_importance() -> None:
    """Hand-built cases where each signal flips the order."""
    pytest.skip(TODO)


def test_search_never_returns_another_users_memories() -> None:
    """Identical text for two users; check the query as well as the result."""
    pytest.skip(TODO)


def test_every_sql_statement_filters_by_user_id() -> None:
    """Wrap the connection, capture statements, assert user_id in each."""
    pytest.skip(TODO)


def test_forget_user_deletes_memories_and_threads() -> None:
    """Both tables are empty for the user afterwards."""
    pytest.skip(TODO)


def test_forget_user_leaves_other_users_untouched() -> None:
    """Another tenant's rows remain."""
    pytest.skip(TODO)


def test_forget_unknown_user_returns_zero() -> None:
    """No error."""
    pytest.skip(TODO)
