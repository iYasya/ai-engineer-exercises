"""Manual review of a random sample (criterion 3)."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from support_synth.models import Example


@dataclass(frozen=True, slots=True)
class ReviewRecord:
    example_id: str
    accepted: bool
    note: str = ""


def sample_for_review(examples: Sequence[Example], k: int = 100, seed: int = 0) -> list[Example]:
    """A reproducible uniform random sample of `k` examples without replacement. Raises
    `ValueError` when fewer than `k` examples exist."""
    raise NotImplementedError


def acceptance_rate(records: Sequence[ReviewRecord], expected: Sequence[Example]) -> float:
    """Accepted / reviewed. Raises `ValueError` unless the records cover exactly the ids in
    `expected` (no gaps, no extras, no duplicates): a partial review must not produce a rate."""
    raise NotImplementedError
