"""Test plan for `liveprep.topological_sort`: replace each `pytest.skip` with real tests."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_course_order_edge_cases() -> None:
    """course_order: empty (`n == 0` returns `[]`, not `None`), one element, duplicate edges,
    large input."""
    pytest.skip(TODO)


def test_course_order_cycle_returns_none() -> None:
    """A cycle (2-cycle, self-loop, a cycle hidden behind an acyclic part) returns `None`, which
    is not the same as the empty order of `n == 0`."""
    pytest.skip(TODO)
