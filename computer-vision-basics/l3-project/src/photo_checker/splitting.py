"""Seller-level train/val/test split."""

from __future__ import annotations

from collections.abc import Sequence

from photo_checker.models import PhotoRecord, Split


def split_by_seller(
    records: Sequence[PhotoRecord],
    *,
    val_fraction: float,
    test_fraction: float,
    seed: int,
) -> Split:
    """Split so that every `seller_id` lands in exactly one of train/val/test.

    Fractions are of SELLERS (not photos) and approximate: each non-empty split gets at least one
    seller when there are enough sellers. Deterministic for a given `seed` regardless of the input
    order. Raises `ValueError` when the fractions are not in (0, 1), their sum is >= 1, or there
    are fewer than 3 sellers.
    """
    raise NotImplementedError


def assert_no_seller_leakage(split: Split) -> None:
    """Raise `ValueError` naming the seller if any `seller_id` appears in more than one part."""
    raise NotImplementedError
