"""Who is asking. Permissions are checked in code from the session, never from model arguments."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal

Role = Literal["agent", "supervisor"]


@dataclass(frozen=True, slots=True)
class UserContext:
    user_id: str
    role: Role
    customer_ids: frozenset[str] = field(default_factory=frozenset)  # customers this user may see


class AccessDenied(Exception):
    pass


def check_customer_access(user: UserContext, customer_id: str) -> None:
    """`supervisor` sees every customer; `agent` only `user.customer_ids`. Raise `AccessDenied`."""
    raise NotImplementedError


def check_can_write(user: UserContext) -> None:
    """Who may create tickets: decide the rule and raise `AccessDenied` otherwise."""
    raise NotImplementedError
