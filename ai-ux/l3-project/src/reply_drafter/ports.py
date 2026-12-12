"""Protocols for everything outside the process: model, retrieval, guardrail, helpdesk, storage."""

from __future__ import annotations

from collections.abc import AsyncIterator, Sequence
from typing import Protocol

from pydantic import BaseModel

from reply_drafter.models import Draft, SentReply, Source, Ticket


class GuardrailVerdict(BaseModel):
    allowed: bool
    reason: str | None = None


class DraftModel(Protocol):
    """Streams the draft text. Closing the iterator (`aclose`) or cancelling the consuming task
    must abort the underlying provider request. Raises `ProviderTimeout` / `ProviderRefusal`."""

    def stream(self, ticket: Ticket, sources: Sequence[Source]) -> AsyncIterator[str]: ...


class Retriever(Protocol):
    async def search(self, query: str, limit: int = 3) -> list[Source]:
        """Most relevant passages first; an empty list means nothing relevant."""
        ...


class Guardrail(Protocol):
    def check(self, text: str) -> GuardrailVerdict: ...


class Helpdesk(Protocol):
    async def get_ticket(self, ticket_id: str) -> Ticket:
        """Raises `KeyError` for an unknown ticket."""
        ...

    async def send_reply(self, reply: SentReply) -> None:
        """The only place a reply leaves the system."""
        ...


class DraftStore(Protocol):
    """Drafts plus a per-draft stack of text snapshots (for undo)."""

    def save(self, draft: Draft) -> None: ...

    def get(self, draft_id: str) -> Draft:
        """Raises `KeyError` for an unknown draft."""
        ...

    def push_snapshot(self, draft_id: str, text: str) -> None: ...

    def pop_snapshot(self, draft_id: str) -> str | None:
        """Most recent snapshot, or `None` when there is nothing to undo."""
        ...
