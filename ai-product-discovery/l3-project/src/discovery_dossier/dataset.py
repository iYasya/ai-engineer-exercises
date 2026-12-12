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
    """Six hand-made tickets in the style of the Bitext customer-support dataset (working test
    infrastructure, not your real set of 100+ rows exported from Bitext, see the README)."""
    rows = [
        ("1", "I want to cancel my order, I ordered it by mistake", "ORDER"),
        ("2", "How do I get my money back for a damaged item?", "REFUND"),
        ("3", "Can you send me a copy of my invoice for last month?", "INVOICE"),
        ("4", "I can't log in to my account, I forgot the password", "ACCOUNT"),
        ("5", "My card was charged twice for the same purchase", "PAYMENT"),
        ("6", "I need to change the shipping address on my order", "SHIPPING"),
    ]
    return [LabelledExample(id=i, text=t, expected=e) for i, t, e in rows]
