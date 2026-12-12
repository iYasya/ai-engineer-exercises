"""The draft pipeline: retrieve, generate, guard, edit, send, undo."""

from __future__ import annotations

from collections.abc import AsyncIterator

from reply_drafter.models import Draft, SentReply, StreamEvent
from reply_drafter.ports import DraftModel, DraftStore, Guardrail, Helpdesk, Retriever


class DraftService:
    def __init__(
        self,
        *,
        retriever: Retriever,
        model: DraftModel,
        guardrail: Guardrail,
        helpdesk: Helpdesk,
        store: DraftStore,
        timeout_seconds: float,
    ) -> None:
        self.retriever = retriever
        self.model = model
        self.guardrail = guardrail
        self.helpdesk = helpdesk
        self.store = store
        self.timeout_seconds = timeout_seconds

    def stream_draft(self, ticket_id: str, *, trace_id: str) -> AsyncIterator[StreamEvent]:
        """Create the draft first, then yield `StateEvent(WAITING, draft_id=...)`, `SourcesEvent`,
        `StateEvent(STREAMING)` and `TextDeltaEvent`s, then `StateEvent(DONE)` and `DoneEvent`.
        The draft is stored with its source ids and `trace_id`.

        Failures yield `StateEvent(ERROR)` + `FailureEvent` (with the draft id) and end the
        stream; the draft is marked FAILED: empty retrieval (the model is not called), a model
        that stalls longer than `timeout_seconds` or raises `ProviderTimeout` itself (the real
        `AnthropicDraftModel` does on an SDK timeout), `ProviderRefusal`, and a guardrail block
        of the accumulated text (nothing blocked is ever shown as a finished draft; the UI drops the
        deltas it already showed when a `FailureEvent` arrives).

        Stop: if the consumer closes the iterator or cancels, the provider stream is closed
        (it must not keep running), the draft is marked STOPPED and keeps its partial text.
        Unknown ticket: `KeyError`."""
        raise NotImplementedError

    async def edit_draft(self, draft_id: str, text: str) -> Draft:
        """Replace the draft text with the user's edit and set status READY. A FAILED or STOPPED
        draft becomes sendable this way (the manual path out of every failure: no dead end).
        A STREAMING or SENT draft cannot be edited (`ValueError`)."""
        raise NotImplementedError

    async def apply_ai_change(self, draft_id: str, new_text: str) -> Draft:
        """Apply an AI-proposed rewrite: store a snapshot of the current text first, then set the
        new text. Same status rule as `edit_draft`: a STREAMING or SENT draft cannot be changed
        (`ValueError`, no snapshot stored)."""
        raise NotImplementedError

    def diff_preview(self, draft_id: str, new_text: str) -> str:
        """Unified diff between the current draft text and `new_text`, for showing before
        `apply_ai_change`. Does not modify anything."""
        raise NotImplementedError

    async def undo(self, draft_id: str) -> Draft:
        """Restore the most recent snapshot. Nothing to undo: `ValueError`, state unchanged.
        A SENT draft cannot be undone (`ValueError`): what was sent stays what the draft says."""
        raise NotImplementedError

    async def send_draft(self, draft_id: str, *, confirmed: bool) -> SentReply:
        """Send via the helpdesk only when `confirmed` is true (else `NotConfirmed`, nothing sent).
        Only READY drafts can be sent, and only once (`ValueError` otherwise). Marks SENT."""
        raise NotImplementedError
