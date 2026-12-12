"""PII detection: the `PiiDetector` protocol, a Presidio-backed detector and recall."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol

from pii_gateway.models import LabelledTicket, PiiSpan, PiiType, Recall


class PiiDetector(Protocol):
    def detect(self, text: str) -> list[PiiSpan]:
        """Return non-overlapping spans sorted by `start`; empty list when there is no PII."""
        ...


class LabelFileDetector:
    """Test infrastructure (already working): returns the labelled spans for known texts.

    Lets gateway tests run without Presidio. Unknown text yields no spans.
    """

    def __init__(self, labelled: Sequence[LabelledTicket]) -> None:
        self._by_text = {item.ticket.text: list(item.spans) for item in labelled}

    def detect(self, text: str) -> list[PiiSpan]:
        return list(self._by_text.get(text, []))


class PresidioDetector:
    """`PiiDetector` over Presidio `AnalyzerEngine` (extra `presidio`, imported lazily).

    Adds a custom recognizer for the internal customer id (`PiiType.CUSTOMER_ID`) and maps
    Presidio entity names to `PiiType`. Overlapping results are resolved (higher score wins).
    Must not download models or call the network when constructed in the default test run.
    """

    def __init__(self, *, language: str = "en", score_threshold: float = 0.4) -> None:
        raise NotImplementedError

    def detect(self, text: str) -> list[PiiSpan]:
        raise NotImplementedError


def load_labelled_tickets(path: str) -> list[LabelledTicket]:
    """Load the labelled set (JSONL, one ticket per line, with character-offset spans).

    Raises `ValueError` on a span outside its text or an unknown PII type.
    """
    raise NotImplementedError


def recall_by_type(
    labelled: Sequence[LabelledTicket], detector: PiiDetector
) -> dict[PiiType, Recall]:
    """Recall per PII type over the labelled set.

    A labelled span counts as found when a detected span of the same type covers it
    (define and document your overlap rule). Types with no labels get `expected == 0`.
    """
    raise NotImplementedError
