"""Getting the dataset onto disk and into pandas. Tests never download anything."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

DEFAULT_DATA_DIR = Path("data")


def fetch_dataset(dest: Path = DEFAULT_DATA_DIR) -> Path:
    """Download the public review dataset documented in the README into `dest`.

    Idempotent: if the expected file already exists, return its path without downloading.
    Writes only under `dest` and returns the path of the CSV that `load_reviews` reads.
    Raises `RuntimeError` on a failed or truncated download (do not leave a partial file).
    """
    raise NotImplementedError


def load_reviews(path: Path) -> pd.DataFrame:
    """Read a CSV with `text` and `label` columns into a DataFrame.

    Raises `FileNotFoundError` if `path` is missing and `ValueError` if a required column is
    absent. Keeps empty or missing texts as they are: cleaning decides what to drop.
    """
    raise NotImplementedError


def explore(df: pd.DataFrame) -> dict[str, object]:
    """Summarise a raw dataset: class balance, missing values per column, text length stats.

    Returns plain, printable values (counts, shares, quantiles) so a notebook or the CLI can
    show them. Does not modify `df`.
    """
    raise NotImplementedError
