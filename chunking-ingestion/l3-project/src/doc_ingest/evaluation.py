"""Chunking-strategy comparison: hit rate@5 on an eval set, rendered as a report."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

from doc_ingest.embeddings import Embedder
from doc_ingest.store import VectorStore


@dataclass(frozen=True)
class EvalQuestion:
    question: str
    document_id: str  # the document that answers it
    expected_phrase: str  # a hit is a retrieved chunk of that document containing this phrase


@dataclass(frozen=True)
class StrategyResult:
    strategy: str
    size: int  # chunk size of the run (the `ChunkingConfig` value)
    overlap: int
    hit_rate_at_k: float
    k: int
    chunk_count: int
    misses: tuple[str, ...]  # questions that failed, for the report


def load_eval_set(path: Path) -> list[EvalQuestion]:
    """Read a JSONL file (one object per line with the three fields).

    Raises `ValueError` for a malformed line (with its line number) and for fewer than 30
    questions, because the report is meaningless below that."""
    raise NotImplementedError


def hit_rate_at_k(
    store: VectorStore,
    embedder: Embedder,
    questions: Sequence[EvalQuestion],
    *,
    strategy: str,
    size: int,
    overlap: int,
    chunk_count: int,
    k: int = 5,
) -> StrategyResult:
    """Share of questions with at least one hit in the top `k`, over a store indexed with one
    chunking strategy. `strategy` (the chunker's `name`), `size`, `overlap` and `chunk_count`
    (chunks in that store) are copied into the result for the report. An empty question list
    raises `ValueError`."""
    raise NotImplementedError


def compare_strategies(results: Sequence[StrategyResult]) -> str:
    """Markdown report: a table with the columns `strategy | size | overlap | chunks | hit@k`,
    plus the misses per strategy and a one-line winner. Requires at least two results, else
    `ValueError`."""
    raise NotImplementedError
