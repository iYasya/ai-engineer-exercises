"""Deduplication and held-out separation (criteria 2 and 3)."""

from __future__ import annotations

from collections.abc import Sequence

from support_synth.models import Example


def normalize(text: str) -> str:
    """Lowercase, collapse whitespace, strip punctuation at the ends. Used for exact matching."""
    raise NotImplementedError


def ngram_jaccard(a: str, b: str, n: int = 3) -> float:
    """Jaccard similarity of word n-gram sets, in [0, 1]. Two empty texts: 1.0; one empty: 0.0."""
    raise NotImplementedError


def dedupe(
    examples: Sequence[Example], threshold: float = 0.8
) -> tuple[list[Example], dict[str, str]]:
    """Keep the first of every group of exact (after `normalize`) or near duplicates
    (`ngram_jaccard` of the questions >= `threshold`). Returns `(kept, dropped)` where `dropped`
    maps a dropped id to the id it duplicates. Order of `kept` follows the input."""
    raise NotImplementedError


def drop_heldout_overlap(
    examples: Sequence[Example], heldout_questions: Sequence[str], threshold: float = 0.8
) -> tuple[list[Example], dict[str, str]]:
    """Remove every example whose question exactly or nearly matches a held-out real question.
    `dropped` maps the example id to the matched held-out question."""
    raise NotImplementedError


def assert_no_overlap(examples: Sequence[Example], heldout_questions: Sequence[str]) -> None:
    """The final guard before writing the set. Raises `LeakageError` listing the offending ids."""
    raise NotImplementedError


class LeakageError(Exception):
    """A synthetic example overlaps the held-out real-data set."""
