"""Binary trees: DFS and level-order BFS."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class TreeNode:
    val: int
    left: TreeNode | None = None
    right: TreeNode | None = None


def max_depth(root: TreeNode | None) -> int:
    """Number of nodes on the longest root-to-leaf path; 0 for an empty tree.

    Complexity: TODO time O(?), space O(?).
    """
    raise NotImplementedError


def level_order(root: TreeNode | None) -> list[list[int]]:
    """Node values grouped by depth, left to right; [] for an empty tree.

    Complexity: TODO time O(?), space O(?).
    """
    raise NotImplementedError
