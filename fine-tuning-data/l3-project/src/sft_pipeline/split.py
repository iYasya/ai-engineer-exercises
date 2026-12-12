"""Leak-free train/val/test splitting and the overlap checks used by the automated test."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from sft_pipeline.models import Dialogue


@dataclass(frozen=True)
class Splits:
    train: list[Dialogue]
    val: list[Dialogue]
    test: list[Dialogue]


def split_by_customer(
    dialogues: Sequence[Dialogue], *, val_fraction: float, test_fraction: float, seed: int
) -> Splits:
    """Split so that every customer lands in exactly one split (group split, never per example).
    Deterministic for a given `seed`. Fractions are approximate (by examples) and must satisfy
    `0 <= val + test < 1`, otherwise `ValueError`."""
    raise NotImplementedError


def customer_overlap(a: Sequence[Dialogue], b: Sequence[Dialogue]) -> set[str]:
    """Customer ids present in both lists."""
    raise NotImplementedError


def ngram_overlap(
    a: Sequence[Dialogue], b: Sequence[Dialogue], n: int = 13
) -> set[tuple[str, ...]]:
    """Word n-grams shared by any dialogue of `a` and any dialogue of `b`."""
    raise NotImplementedError
