"""Oxford-IIIT Pets split: a stratified val taken from trainval, the official test untouched."""

from __future__ import annotations

from collections.abc import Sequence

from photo_checker.models import PhotoRecord, Split


def pets_splits(
    trainval: Sequence[PhotoRecord],
    test: Sequence[PhotoRecord],
    *,
    val_fraction: float,
    seed: int,
) -> Split:
    """Build the three parts from the official Oxford-IIIT Pets `trainval` and `test` lists.

    `val` is a stratified sample of `trainval`: every breed contributes about `val_fraction` of
    its photos (at least one, and never all of them); the rest of `trainval` is `train`. `test` is
    returned exactly as given (same records, same order): it is never sampled or shuffled.
    Deterministic for a given `seed` regardless of the input order. Raises `ValueError` when
    `val_fraction` is not in (0, 1) or a breed has fewer than 2 photos in `trainval`.
    """
    raise NotImplementedError
