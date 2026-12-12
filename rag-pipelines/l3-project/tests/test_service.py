"""Test plan: the service end to end with fakes (criteria 3 and 5, refusal)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


async def test_answer_with_valid_citations_returns_answered_status() -> None:
    pytest.skip(TODO)


async def test_answer_with_invented_citation_is_regenerated() -> None:
    pytest.skip(TODO)


async def test_answer_rejected_after_max_regenerations_still_invalid() -> None:
    pytest.skip(TODO)


async def test_answer_without_any_citation_is_not_accepted() -> None:
    pytest.skip(TODO)


async def test_no_chunk_above_threshold_refuses_without_calling_generator() -> None:
    """`ScriptedGenerator.contexts` stays empty."""
    pytest.skip(TODO)


async def test_ten_out_of_corpus_questions_are_all_refused() -> None:
    pytest.skip(TODO)


async def test_twenty_questions_show_invented_sources_never_returned() -> None:
    """Mix valid and invented replies; none of the returned citations may be invented."""
    pytest.skip(TODO)


async def test_generator_error_propagates_instead_of_becoming_a_refusal() -> None:
    pytest.skip(TODO)


async def test_trace_records_stage_latency_tokens_and_cost() -> None:
    pytest.skip(TODO)


async def test_regeneration_adds_usage_and_cost_of_every_call() -> None:
    pytest.skip(TODO)


async def test_trace_lists_chunk_ids_that_went_into_the_prompt() -> None:
    pytest.skip(TODO)
