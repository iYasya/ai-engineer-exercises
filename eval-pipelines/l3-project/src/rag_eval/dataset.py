"""Versioned evaluation dataset."""

from __future__ import annotations

from pathlib import Path

from rag_eval.models import Dataset, EvalCase


def dataset_version(cases: list[EvalCase]) -> str:
    """Content hash (hex, first 12 chars) of the cases: stable across case order and file
    formatting, different when any field of any case changes."""
    raise NotImplementedError


def load_dataset(path: Path) -> Dataset:
    """Read a JSONL file (one `EvalCase` per line, blank lines ignored) and set `version`.

    Raises `ValueError` with the line number for an invalid line."""
    raise NotImplementedError


def validate_dataset(
    dataset: Dataset, *, min_cases: int = 100, min_negatives: int = 15
) -> list[str]:
    """Return human-readable problems (empty list = valid): duplicate ids, fewer than `min_cases`,
    an answerable case without `expected_answer` or `relevant_sources`, a negative case with
    `relevant_sources`, fewer than `min_negatives` (15)
    negative cases."""
    raise NotImplementedError
