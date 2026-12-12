"""Store of verified question -> SQL pairs. Implement `select_examples`."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from chat_sql.schema import Embedder


@dataclass(frozen=True, slots=True)
class VerifiedPair:
    question: str
    sql: str
    tables: frozenset[str]


class VerifiedPairStore:
    """An in-memory store loaded from a JSONL file; every entry has been run and checked by a
    human, so it is safe to show to the model as a few-shot example."""

    def __init__(self, pairs: list[VerifiedPair], embedder: Embedder) -> None:
        self.pairs = pairs
        self.embedder = embedder

    @classmethod
    def from_jsonl(cls, path: Path, embedder: Embedder) -> VerifiedPairStore:
        """One JSON object per line: `question`, `sql`, `tables` (list). Blank lines are
        ignored; a malformed line raises `ValueError` naming the line number."""
        raise NotImplementedError

    async def add(self, pair: VerifiedPair) -> None:
        """Add a pair. Raises `ValueError` if the same question (case-insensitive, trimmed) is
        already stored."""
        raise NotImplementedError

    async def select_examples(
        self, question: str, linked_tables: set[str], *, k: int = 3
    ) -> list[VerifiedPair]:
        """Up to `k` pairs most similar to `question`. Only pairs whose `tables` are a subset of
        `linked_tables` are eligible (an example must not mention a table the model cannot see).
        Most similar first; ties broken by insertion order."""
        raise NotImplementedError
