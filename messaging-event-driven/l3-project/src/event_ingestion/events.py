"""The event envelope that travels outbox -> SNS -> SQS -> consumer."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Literal

EventType = Literal["document.uploaded", "document.parsed"]


@dataclass(frozen=True)
class DocumentEvent:
    """A CloudEvents-style envelope. `event_id` is created once, when the outbox row is written,
    and never changes: it is the idempotency key for every consumer, whatever the relay or SQS
    redelivers."""

    event_id: str
    event_type: EventType
    document_id: str
    trace_id: str
    occurred_at: datetime
    data: dict[str, Any] = field(default_factory=dict)

    def to_body(self) -> str:
        """Serialize to the JSON message body. `from_body(to_body(e)) == e`."""
        raise NotImplementedError

    @classmethod
    def from_body(cls, body: str) -> DocumentEvent:
        """Parse a message body. `ValueError` on malformed JSON, missing fields or an unknown
        event type: such a message is a poison message and must not be retried forever."""
        raise NotImplementedError
