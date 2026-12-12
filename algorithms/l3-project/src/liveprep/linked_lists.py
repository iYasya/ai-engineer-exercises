"""Linked lists: reversal and fast/slow pointers."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ListNode:
    val: int
    next: ListNode | None = None


def from_list(values: list[int]) -> ListNode | None:
    """Test helper (working): build a linked list."""
    head: ListNode | None = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def to_list(head: ListNode | None) -> list[int]:
    """Test helper (working): flatten a linked list."""
    out: list[int] = []
    while head is not None:
        out.append(head.val)
        head = head.next
    return out


def reverse_list(head: ListNode | None) -> ListNode | None:
    """Reverse the list and return the new head.

    Complexity: TODO time O(?), space O(?).
    """
    raise NotImplementedError


def has_cycle(head: ListNode | None) -> bool:
    """True if following `next` ever revisits a node (Floyd fast/slow, O(1) space).

    Complexity: TODO time O(?), space O(?).
    """
    raise NotImplementedError
