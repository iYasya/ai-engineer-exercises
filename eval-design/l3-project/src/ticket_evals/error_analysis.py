"""Error analysis: free-form notes first, failure modes second, counts last. The report that
explains the taxonomy is a document you write; this module only holds and counts the data."""

from __future__ import annotations

from collections import Counter
from collections.abc import Sequence
from pathlib import Path

from pydantic import BaseModel


class TraceNote(BaseModel):
    """One free-form note about one trace, written before any taxonomy exists."""

    trace_id: str
    note: str  # empty string = the trace looked fine


class FailureMode(BaseModel):
    """A named group of notes, e.g. "refund request labelled as billing/low priority"."""

    name: str
    definition: str
    trace_ids: list[str]


def load_notes(path: Path) -> list[TraceNote]:
    """Read `eval/notes.jsonl`. Raises `ValueError` on a malformed row or a repeated trace id."""
    raise NotImplementedError


def load_failure_modes(path: Path) -> list[FailureMode]:
    """Read `eval/failure_modes.jsonl`."""
    raise NotImplementedError


def validate_taxonomy(
    notes: Sequence[TraceNote],
    modes: Sequence[FailureMode],
    min_traces: int = 50,
    min_modes: int = 5,
) -> list[str]:
    """Return problems, empty when fine: fewer than `min_traces` noted traces, fewer than
    `min_modes` modes, a trace id in a mode that has no note, or a non-empty note that no mode
    explains. A trace may belong to several modes."""
    raise NotImplementedError


def mode_frequencies(notes: Sequence[TraceNote], modes: Sequence[FailureMode]) -> Counter[str]:
    """Count traces per failure mode name, plus `"(no failure)"` for traces with an empty note.
    Frequencies are relative to the number of noted traces, so callers divide by `len(notes)`."""
    raise NotImplementedError
