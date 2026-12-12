"""One-off data preparation: the adult dataset as a numeric CSV that `load_splits` can read."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path


def prepare_adult(path: Path) -> Path:
    """Fetch adult (`sklearn.datasets.fetch_openml("adult", version=2)`, network), map the target
    `class` (">50K" / "<=50K") to 1 / 0, one-hot encode the categorical columns, handle missing
    values so that no NaN is left, and write one numeric CSV with the target column named `class`
    to `path` (parent folders are created). Returns `path`.

    Never called from the default tests; the `live` test exercises it.
    """
    raise NotImplementedError


def main(argv: Sequence[str] | None = None) -> int:
    """`python -m tabular_classifier.prepare [PATH]` (default `data/adult.csv`, the `data_path` of
    `config.example.toml`): call `prepare_adult(PATH)` and print the written path. Returns the exit
    code. Needs the network; never called from the default tests."""
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
