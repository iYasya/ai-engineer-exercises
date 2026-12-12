"""Loading the test set agreed with the customer."""

from __future__ import annotations

from pathlib import Path

from poc_scoping.models import LabeledEmail


def load_test_set(path: Path) -> list[LabeledEmail]:
    """Load a JSON Lines file: one `LabeledEmail` per line.

    Skips blank lines. Raises `ValueError` (with the line number) on invalid JSON or a schema
    mismatch, and on duplicate ids. Raises `FileNotFoundError` if the file is missing.
    """
    raise NotImplementedError
