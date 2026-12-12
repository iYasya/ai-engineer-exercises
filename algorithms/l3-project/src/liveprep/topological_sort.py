"""Topological sort (Kahn's algorithm or DFS)."""

from __future__ import annotations


def course_order(n: int, prerequisites: list[tuple[int, int]]) -> list[int] | None:
    """A valid order of courses 0..n-1 where (a, b) means b before a; `None` if there is a cycle.

    `n == 0` is not a cycle: the answer is the empty list, so `[]` and `None` stay distinct.

    Complexity: TODO time O(?), space O(?).
    """
    raise NotImplementedError
