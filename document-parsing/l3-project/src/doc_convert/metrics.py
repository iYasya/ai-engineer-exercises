"""Quality metrics against ground truth. Pure functions: easy to test first."""

from __future__ import annotations

from collections.abc import Sequence


def cer(reference: str, hypothesis: str) -> float:
    """Character error rate: Levenshtein distance over characters divided by `len(reference)`.

    Decide and document the normalisation (whitespace, Unicode form). An empty reference gives
    0.0 for an empty hypothesis and 1.0 otherwise rather than dividing by zero.
    """
    raise NotImplementedError


def table_cell_accuracy(
    expected: Sequence[Sequence[str]], actual: Sequence[Sequence[str]]
) -> float:
    """Share of expected cells that are present, with the same text, at the same row and column
    in `actual`, 0.0-1.0. Missing rows or columns count as wrong cells; extra ones are ignored
    or penalised, as documented."""
    raise NotImplementedError


def reading_order_errors(expected: Sequence[str], actual: Sequence[str]) -> int:
    """Number of block pairs whose relative order differs between the expected and actual block
    sequences (Kendall-tau-style inversions over the blocks found in both).

    Blocks missing from `actual` are not order errors (they hurt CER instead). Raises
    `ValueError` for duplicate block texts in `expected`, since order would be ambiguous.
    """
    raise NotImplementedError
