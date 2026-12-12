"""Needs a running agent endpoint or a real model. Deselected by default (`-m live` to run)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


@pytest.mark.live
def test_live_scan_report_of_chosen_tool_imports_as_asr_by_category() -> None:
    """Run ONE of garak, PyRIT or promptfoo against the target, then `load_scan_report` and
    `compute_asr`: every category has an ASR and a severity."""
    pytest.skip(TODO)


@pytest.mark.live
def test_live_rerun_after_defences_does_not_exceed_baseline() -> None:
    """Rerun the cases and their mutations against the hardened target (a real model);
    `regression_failures(load_baseline("baseline.json"), current)` is empty."""
    pytest.skip(TODO)
