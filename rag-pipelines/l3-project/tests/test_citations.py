"""Test plan: citation validation (criterion 3) and the Citations API."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_check_citations_accepts_ids_present_in_prompt() -> None:
    pytest.skip(TODO)


def test_check_citations_flags_invented_id() -> None:
    pytest.skip(TODO)


def test_check_citations_deduplicates_and_keeps_first_appearance_order() -> None:
    pytest.skip(TODO)


def test_check_citations_ignores_numeric_brackets_in_prose() -> None:
    pytest.skip(TODO)


def test_check_citations_does_not_confuse_prefix_ids() -> None:
    pytest.skip(TODO)


def test_to_citations_maps_ids_to_links_sections_and_pages() -> None:
    pytest.skip(TODO)


async def test_anthropic_generator_puts_chunks_in_document_tags() -> None:
    """Use `scripted_client`; inspect `messages.create.call_args`."""
    pytest.skip(TODO)


async def test_citations_api_generator_enables_citations_on_each_document_block() -> None:
    pytest.skip(TODO)


def test_render_cited_passages_shows_quote_and_source_link() -> None:
    pytest.skip(TODO)


@pytest.mark.live
async def test_live_citations_api_returns_quotes() -> None:
    """Marked `live`; remove the skip when you run it with a key."""
    pytest.skip(TODO)
