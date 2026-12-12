"""Reversible pseudonymisation with request-scoped typed placeholders."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from pii_gateway.models import PiiSpan


@dataclass(slots=True)
class PlaceholderMap:
    """Placeholder -> original value. Lives only inside one request; never persisted or logged."""

    values: dict[str, str] = field(default_factory=dict)

    def __repr__(self) -> str:
        return f"PlaceholderMap(<{len(self.values)} entries>)"


def pseudonymize(text: str, spans: Sequence[PiiSpan]) -> tuple[str, PlaceholderMap]:
    """Replace each span with `<TYPE_n>` (`<PERSON_1>`, `<EMAIL_1>`, ...).

    The same value of the same type gets the same placeholder; numbering is per type, starting
    at 1, in order of first appearance. Spans must not overlap (`ValueError` otherwise).
    """
    raise NotImplementedError


def restore(text: str, mapping: PlaceholderMap) -> str:
    """Put original values back into a model response.

    Unknown placeholders (e.g. invented by the model) are left untouched. Must not re-scan
    restored values for placeholders.
    """
    raise NotImplementedError
