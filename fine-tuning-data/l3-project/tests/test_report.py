"""Report with counts before and after every filter (project: report)."""

from __future__ import annotations

import pytest

TODO = "write this test"


def test_report_counts_chain_between_steps() -> None:
    """before of a step equals after of the previous."""
    pytest.skip(TODO)


def test_report_initial_and_final() -> None:
    """initial is the input size, final the last after."""
    pytest.skip(TODO)


def test_empty_steps_return_input_unchanged() -> None:
    """Empty step list."""
    pytest.skip(TODO)


def test_step_that_adds_examples_raises() -> None:
    """ValueError on a misbehaving step."""
    pytest.skip(TODO)


def test_render_report_has_a_row_per_step_and_a_total() -> None:
    """Text table check."""
    pytest.skip(TODO)
