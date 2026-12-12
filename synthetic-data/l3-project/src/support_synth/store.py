"""JSONL persistence for examples and reports."""

from __future__ import annotations

from collections.abc import Iterable
from pathlib import Path

from support_synth.models import Example


def write_examples(path: Path, examples: Iterable[Example]) -> int:
    """Write one JSON object per line, provenance included. Returns the count. Written to a
    temp file and renamed, so a crash never leaves a half-written dataset."""
    raise NotImplementedError


def read_examples(path: Path) -> list[Example]:
    """Inverse of `write_examples`. A line that does not validate raises `ValueError` with its
    line number."""
    raise NotImplementedError
