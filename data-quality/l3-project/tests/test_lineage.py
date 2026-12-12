"""Test plan: lineage events and graph questions. Real Marquez is `integration`."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_step_emits_start_then_complete_with_inputs_and_outputs() -> None:
    pytest.skip(TODO)


def test_failing_step_emits_fail_and_reraises() -> None:
    pytest.skip(TODO)


def test_sink_error_does_not_break_the_step() -> None:
    pytest.skip(TODO)


def test_downstream_of_source_table_includes_chunks_and_vector_index() -> None:
    pytest.skip(TODO)


def test_downstream_ignores_failed_runs_and_terminates_on_cycles() -> None:
    pytest.skip(TODO)


def test_lineage_path_returns_job_names_from_source_to_index() -> None:
    pytest.skip(TODO)


def test_to_openlineage_builds_a_valid_run_event() -> None:
    """Required keys, ISO time with offset, UUID run id, dataset refs; naive time raises."""
    pytest.skip(TODO)


@pytest.mark.integration
def test_marquez_shows_lineage_from_source_table_to_vector_index() -> None:
    """`MarquezLineage` against a running Marquez (`docker compose up`, you write the file);
    deselected by default."""
    pytest.skip(TODO)
