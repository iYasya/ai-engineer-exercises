"""Graphs: topological sort and union-find."""

from __future__ import annotations


def course_order(n: int, prerequisites: list[tuple[int, int]]) -> list[int]:
    """A valid order of courses 0..n-1 where (a, b) means b before a; [] if there is a cycle.

    Complexity: TODO time O(?), space O(?).
    """
    raise NotImplementedError


def count_components(n: int, edges: list[tuple[int, int]]) -> int:
    """Number of connected components of an undirected graph (use union-find).

    Complexity: TODO time O(?), space O(?).
    """
    raise NotImplementedError
