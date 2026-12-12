"""Test plan: both chunkers (criterion 1)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_fixed_chunks_never_exceed_max_tokens() -> None:
    pytest.skip(TODO)


def test_fixed_overlap_matches_ratio_between_neighbours() -> None:
    pytest.skip(TODO)


def test_fixed_offsets_slice_page_text_back_to_chunk_text() -> None:
    pytest.skip(TODO)


def test_invalid_config_raises_value_error() -> None:
    pytest.skip(TODO)


def test_structure_cuts_at_headings_and_stores_heading_path() -> None:
    pytest.skip(TODO)


def test_structure_never_splits_fenced_code_block() -> None:
    """A '# not a heading' line inside a fence must not cut."""
    pytest.skip(TODO)


def test_structure_never_splits_a_table() -> None:
    pytest.skip(TODO)


def test_structure_chunks_do_not_span_sections() -> None:
    pytest.skip(TODO)


def test_structure_size_and_overlap_are_configurable() -> None:
    pytest.skip(TODO)


def test_every_chunk_has_source_page_section_hash_and_model_metadata() -> None:
    pytest.skip(TODO)


def test_chunk_ids_are_deterministic_across_runs() -> None:
    pytest.skip(TODO)


def test_metadata_offsets_point_to_exact_place_in_original() -> None:
    pytest.skip(TODO)
