"""The smoke subset that runs on PRs."""

from __future__ import annotations

from rag_eval.models import Dataset


def select_smoke(dataset: Dataset, size: int = 50, seed: int = 0) -> Dataset:
    """Deterministic subset of `size` cases (all of them when the dataset is smaller): the same
    `seed` always gives the same ids, the share of negative cases is kept (round up, at least one
    when the dataset has any), and the result keeps the original `version` plus a note that it
    is a subset (design the field)."""
    raise NotImplementedError
