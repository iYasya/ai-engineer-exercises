"""Group expansion: user -> every group they belong to, nested groups included."""

from __future__ import annotations

from .source import SourceClient


async def expand_user_principals(
    source: SourceClient, user_id: str, group_ids: frozenset[str]
) -> frozenset[str]:
    """Principals of a user: the user id plus every group that contains the user directly or
    through nested groups. `group_ids` is the set of all groups to consider (e.g. from SCIM).
    Must terminate on cyclic group nesting (A in B in A)."""
    raise NotImplementedError


def can_see(chunk_principals: frozenset[str], user_principals: frozenset[str]) -> bool:
    """True when the user's principals intersect the chunk's allowed principals.
    An empty ACL means nobody (deny by default)."""
    raise NotImplementedError
