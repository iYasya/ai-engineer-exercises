"""Scan run artefacts (logs, traces) for original PII values."""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field


@dataclass(frozen=True, slots=True)
class Leak:
    source: str  # e.g. "log" or "trace"
    record_index: int
    value_hash: str  # never the value itself


@dataclass(slots=True)
class RecordingTracer:
    """Test infrastructure (already working): collects span names and attributes as text."""

    spans: list[str] = field(default_factory=list)

    def record(self, name: str, **attributes: object) -> None:
        self.spans.append(f"{name} {attributes}")


def scan_for_pii(source: str, records: Sequence[str], values: Iterable[str]) -> list[Leak]:
    """Return a `Leak` for every record containing any original value.

    Matching is case-insensitive and also finds values split by whitespace normalisation
    (decide and document how far you go: e.g. phone formats, IBAN with spaces). A leak report
    must not contain the value itself, only a hash.
    """
    raise NotImplementedError
