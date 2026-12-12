"""Test plan: the three agents under a supervisor (README criterion 1 is partly a document)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_supervisor_runs_researcher_then_analyst_then_writer() -> None:
    """Check the order of `ScriptedRunner.requests`."""
    pytest.skip(TODO)


def test_context_is_passed_as_artifact_ids_not_full_text() -> None:
    """The analyst receives ids of the researcher's artifacts."""
    pytest.skip(TODO)


def test_independent_subtopics_run_researchers_concurrently() -> None:
    """Two researchers overlap in time; the saved state stays consistent."""
    pytest.skip(TODO)


def test_report_cites_only_sources_found_by_the_researcher() -> None:
    pytest.skip(TODO)


def test_unknown_agent_name_in_runner_raises_value_error() -> None:
    pytest.skip(TODO)
