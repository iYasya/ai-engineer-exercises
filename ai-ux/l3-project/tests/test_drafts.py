"""Test plan: sources, editing, explicit send and undo (criteria 2 and 3)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


async def test_every_draft_exposes_the_sources_it_used() -> None:
    pytest.skip(TODO)


async def test_model_receives_the_retrieved_sources() -> None:
    """`model.seen_source_ids`."""
    pytest.skip(TODO)


async def test_edit_replaces_text_and_keeps_ready_status() -> None:
    pytest.skip(TODO)


async def test_nothing_is_sent_while_streaming_or_after_edit() -> None:
    """`helpdesk.outbox` stays empty."""
    pytest.skip(TODO)


async def test_send_without_confirmation_raises_and_sends_nothing() -> None:
    pytest.skip(TODO)


async def test_send_confirmed_sends_the_edited_text_once() -> None:
    pytest.skip(TODO)


async def test_second_send_and_send_of_failed_draft_are_rejected() -> None:
    pytest.skip(TODO)


async def test_sent_draft_cannot_be_edited() -> None:
    pytest.skip(TODO)


async def test_diff_preview_shows_changes_and_modifies_nothing() -> None:
    pytest.skip(TODO)


async def test_apply_ai_change_stores_a_snapshot_then_changes_text() -> None:
    pytest.skip(TODO)


async def test_undo_restores_the_previous_text() -> None:
    pytest.skip(TODO)


async def test_multiple_applied_changes_undo_in_reverse_order() -> None:
    pytest.skip(TODO)


async def test_undo_with_nothing_to_undo_raises_and_keeps_state() -> None:
    pytest.skip(TODO)


async def test_sent_draft_rejects_ai_change_and_undo() -> None:
    """`apply_ai_change` and `undo` on a SENT draft raise `ValueError`; text stays as sent."""
    pytest.skip(TODO)


def test_seeded_helpdesk_has_20_tickets_and_kb_has_5_to_10_sources() -> None:
    """`load_tickets()` and `load_kb()` read `data/*.json`."""
    pytest.skip(TODO)
