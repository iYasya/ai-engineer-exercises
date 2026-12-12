"""Test plan: error analysis data and taxonomy. Each test is skipped until written."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_notes_and_traces_load_from_jsonl() -> None:
    pytest.skip(TODO)


def test_repeated_trace_id_in_notes_is_rejected() -> None:
    pytest.skip(TODO)


def test_taxonomy_needs_50_noted_traces() -> None:
    pytest.skip(TODO)


def test_taxonomy_needs_5_failure_modes() -> None:
    pytest.skip(TODO)


def test_mode_referencing_trace_without_note_is_flagged() -> None:
    pytest.skip(TODO)


def test_note_explained_by_no_mode_is_flagged() -> None:
    pytest.skip(TODO)


def test_frequencies_count_traces_per_mode_and_no_failure() -> None:
    pytest.skip(TODO)


def test_trace_in_two_modes_counts_in_both() -> None:
    pytest.skip(TODO)
