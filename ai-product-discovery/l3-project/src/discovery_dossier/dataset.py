"""Labelled set: loading, validation and a tiny working seed for tests."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from discovery_dossier.models import LabelledExample


def load_examples(path: Path) -> list[LabelledExample]:
    """Read examples from a JSONL file (one `LabelledExample` per line).

    Raises `ValueError` naming the line number on malformed JSON or a failed schema check.
    Blank lines are skipped. Ids must be unique, otherwise `ValueError`.
    """
    raise NotImplementedError


def validate_dataset(
    examples: Sequence[LabelledExample], *, min_size: int = 100, min_per_label: int = 3
) -> list[str]:
    """Return human-readable problems (empty list = fine).

    Checks: at least `min_size` examples; every label has at least `min_per_label` examples;
    no duplicate `text`. Never raises on bad data, it only reports.
    """
    raise NotImplementedError


def seed_examples() -> list[LabelledExample]:
    """Six hand-made examples for tests (working test infrastructure, not your real set)."""
    rows = [
        ("1", "UBER *TRIP 12.40", "transport"),
        ("2", "Starbucks Coffee 5.10", "food"),
        ("3", "AWS EMEA invoice 220.00", "software"),
        ("4", "Shell fuel 48.00", "transport"),
        ("5", "Slack subscription", "software"),
        ("6", "Bakery Nowak 8.30", "food"),
    ]
    return [LabelledExample(id=i, text=t, expected=e) for i, t, e in rows]
