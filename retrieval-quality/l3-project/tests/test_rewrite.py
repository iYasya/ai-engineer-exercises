"""Test plan: query rewriting, each mode on its own (criterion 3)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_standalone_rewrite_resolves_follow_up_using_history() -> None:
    pytest.skip(TODO)


def test_standalone_without_history_skips_model() -> None:
    pytest.skip(TODO)


def test_standalone_empty_model_output_falls_back_to_original() -> None:
    pytest.skip(TODO)


def test_multi_query_returns_original_first_and_dedupes() -> None:
    pytest.skip(TODO)


def test_multi_query_garbage_output_degrades_to_original() -> None:
    pytest.skip(TODO)


def test_retriever_rewrite_off_makes_no_llm_calls() -> None:
    pytest.skip(TODO)


def test_multi_query_results_are_fused_with_rrf() -> None:
    pytest.skip(TODO)


def test_anthropic_text_model_sends_system_and_user_and_joins_text() -> None:
    """Mock `AsyncAnthropic` (`create_autospec`); no network."""
    pytest.skip(TODO)


def test_cross_encoder_reranker_scores_in_input_order() -> None:
    """Inject a fake `CrossEncoder` (monkeypatch the lazy import); no model download."""
    pytest.skip(TODO)


def test_cross_encoder_reranker_empty_input_returns_empty_list() -> None:
    pytest.skip(TODO)


def test_rewrite_report_has_raw_standalone_and_multi_query_rows() -> None:
    """The table `mode | recall@5` over the 15 conversational cases has exactly the rows raw,
    standalone and multi-query, each with a recall@5 value."""
    pytest.skip(TODO)
