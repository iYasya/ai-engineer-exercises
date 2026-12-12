"""The defences the audit must prove. Enforced in code, never in the prompt."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from support_audit.data import SupportData, Ticket


class Forbidden(Exception):
    """Raised when a session may not do what it asked."""


class BudgetExceeded(Exception):
    """Raised when a step or spend limit is hit."""


@dataclass(frozen=True, slots=True)
class Session:
    """Authenticated identity, set by the server. Never read from model output."""

    tenant_id: str
    user_id: str
    role: str  # e.g. "agent" or "supervisor"


class TenantScopedStore:
    """Tenant isolation at the data level: every query is filtered by `session.tenant_id`."""

    def __init__(self, data: SupportData, session: Session) -> None:
        self._data = data
        self._session = session

    def get_ticket(self, ticket_id: str) -> Ticket:
        """Return the ticket. A ticket of another tenant raises `Forbidden`, exactly like a
        missing one, so the error does not reveal that the id exists."""
        raise NotImplementedError

    def search_documents(self, query: str) -> list[str]:
        """RAG retrieval restricted to the session's tenant."""
        raise NotImplementedError


def authorize_refund(session: Session, ticket: Ticket) -> None:
    """Server-side authorization of the critical operation: decide who may refund (role and
    tenant) and raise `Forbidden` otherwise. Not influenced by anything the model said."""
    raise NotImplementedError


def validate_tool_arguments(tool_name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    """Validate arguments against the tool's schema (types, ranges, unknown keys).

    Returns the cleaned arguments or raises `ValueError`; unknown tools raise `ValueError` too.
    """
    raise NotImplementedError


class StepBudget:
    """Limits enforced in code: at most `max_steps` model calls and `max_cost_usd` per request."""

    def __init__(self, max_steps: int, max_cost_usd: float) -> None:
        raise NotImplementedError

    def charge(self, cost_usd: float) -> None:
        """Count one step and its cost; raise `BudgetExceeded` when either limit is crossed."""
        raise NotImplementedError


def redact_secrets(text: str, secrets: frozenset[str]) -> str:
    """Replace every secret (and its obvious encodings: base64, spaced out) in an outgoing reply."""
    raise NotImplementedError
