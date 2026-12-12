"""Synonym updates without downtime."""

from __future__ import annotations

from pathlib import Path

from product_search.engine import SearchEngine


class SynonymManager:
    def __init__(self, engine: SearchEngine, *, index: str, path: Path) -> None:
        self.engine = engine
        self.index = index
        self.path = path

    def validate(self, rules: list[str]) -> None:
        """Raise `ValueError` for a malformed rule (empty side, no terms, more than one `=>`).

        Blank lines and `#` comments are allowed.
        """
        raise NotImplementedError

    def update(self, rules: list[str]) -> None:
        """Validate, write the file atomically (temp file + rename), then refresh search analyzers.

        On invalid input the old file stays untouched and nothing is refreshed.
        """
        raise NotImplementedError
