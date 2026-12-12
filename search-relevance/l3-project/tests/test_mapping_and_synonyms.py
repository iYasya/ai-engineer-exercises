"""Test plan: criterion 1, analyzers and synonyms."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_index_body_has_index_and_search_analyzers() -> None:
    pytest.skip(TODO)


def test_title_is_text_with_keyword_multifield_and_brand_is_keyword() -> None:
    pytest.skip(TODO)


def test_embedding_field_is_knn_vector_with_given_dim() -> None:
    pytest.skip(TODO)


def test_synonym_filter_is_search_time_only_and_updateable() -> None:
    pytest.skip(TODO)


def test_invalid_synonym_rule_is_rejected_and_file_untouched() -> None:
    pytest.skip(TODO)


def test_update_writes_file_atomically_and_refreshes_analyzers() -> None:
    """Use FakeSearchEngine.refreshed."""
    pytest.skip(TODO)


@pytest.mark.integration
def test_synonym_change_applies_without_reindex_or_downtime() -> None:
    """integration"""
    pytest.skip(TODO)
