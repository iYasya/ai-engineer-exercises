"""Shared data types."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum


class PiiType(StrEnum):
    PERSON = "PERSON"
    EMAIL = "EMAIL"
    PHONE = "PHONE"
    IBAN = "IBAN"
    CUSTOMER_ID = "CUSTOMER_ID"  # internal customer id, e.g. "CUST-004217" (define the format)


@dataclass(frozen=True, slots=True)
class PiiSpan:
    """Half-open character range `[start, end)` of `text` holding one PII value."""

    start: int
    end: int
    type: PiiType
    score: float = 1.0


@dataclass(frozen=True, slots=True)
class Ticket:
    ticket_id: str
    user_id: str
    text: str


@dataclass(frozen=True, slots=True)
class LabelledTicket:
    """A ticket with manual labels: `spans` is the ground truth."""

    ticket: Ticket
    spans: tuple[PiiSpan, ...]


@dataclass(frozen=True, slots=True)
class Recall:
    """Recall for one PII type: `found` of `expected` labelled spans were detected."""

    type: PiiType
    expected: int
    found: int

    @property
    def value(self) -> float:
        return self.found / self.expected if self.expected else 1.0


@dataclass(slots=True)
class ErasureReport:
    """Per-store count of removed items. Contains counts only, never user data."""

    user_ref: str
    removed: dict[str, int] = field(default_factory=dict)
