"""The ONE preprocessing implementation, imported by training, batch scoring and the API."""

from __future__ import annotations

from collections.abc import Sequence

from retrain_pipeline.models import FeatureParams, FeatureVector, RawRow

FEATURE_NAMES: tuple[str, ...] = ()
"""TODO: the ordered feature names of your dataset."""


def fit_feature_params(rows: Sequence[RawRow]) -> FeatureParams:
    """Learn the preprocessing state (fill values, vocabularies) from TRAINING rows only.
    Deterministic for identical rows. Raises `ValueError` on an empty input."""
    raise NotImplementedError


def build_features(row: RawRow, params: FeatureParams) -> FeatureVector:
    """Turn one raw row into a feature vector of length `len(FEATURE_NAMES)`.

    Pure and deterministic: no clock, no randomness, no I/O, no state fitted at call time.
    Everything learned during training comes from `params` (a category outside its vocabulary
    maps to a fixed "unknown" encoding). A missing required field or a malformed value raises
    `ValueError` naming the field.
    """
    raise NotImplementedError


def build_matrix(rows: Sequence[RawRow], params: FeatureParams) -> list[FeatureVector]:
    """`build_features` applied to every row with the same `params`, preserving order."""
    raise NotImplementedError
