"""Stage 1b: the versioned pair dataset."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from preference_tuning.models import DatasetVersion, PreferencePair


def content_hash(pairs: Sequence[PreferencePair]) -> str:
    """A stable hash of the pairs (order-independent, independent of dict key order).
    Equal data gives an equal hash; any changed text, score or prompt id changes it."""
    raise NotImplementedError


def save_dataset(
    pairs: Sequence[PreferencePair],
    root: Path,
    *,
    sft_model: str,
    created_by: str,
    num_dropped_ties: int,
    params: dict[str, str | int | float],
) -> DatasetVersion:
    """Write `<root>/<version>/pairs.jsonl` (TRL records plus ids and scores) and
    `<root>/<version>/manifest.json`, and return the manifest. Saving identical pairs twice is
    idempotent (same version, same files). Validates every pair first; raises `ValueError`."""
    raise NotImplementedError


def load_dataset(root: Path, version: str) -> tuple[DatasetVersion, list[PreferencePair]]:
    """Read a stored version back. Raises `FileNotFoundError` for an unknown version and
    `ValueError` when the stored pairs no longer match the manifest hash."""
    raise NotImplementedError
