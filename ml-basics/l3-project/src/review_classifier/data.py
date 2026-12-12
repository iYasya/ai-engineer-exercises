"""Getting the dataset onto disk and into pandas. Tests never download anything."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

DEFAULT_DATA_DIR = Path("data")
HF_REPO_ID = "McAuley-Lab/Amazon-Reviews-2023"
HF_FILENAME = "raw/review_categories/All_Beauty.jsonl"
N_REVIEWS = 50_000


def label_from_rating(rating: float) -> str | None:
    """Map a star rating to a label: <= 2 -> `negative`, >= 4 -> `positive`, 3 -> None (dropped).

    Raises `ValueError` for a rating outside 1..5 or NaN.
    """
    raise NotImplementedError


def fetch_dataset(dest: Path = DEFAULT_DATA_DIR) -> Path:
    """Download the Task 1 data and write `dest/reviews.csv` with `text` and `label` columns.

    Source: `hf_hub_download(HF_REPO_ID, HF_FILENAME, repo_type="dataset")` (needs the optional
    `fetch` extra: `uv sync --extra fetch`), then `pd.read_json(..., lines=True, nrows=N_REVIEWS)`.
    The text is the review `text` field; the label comes from `rating` via `label_from_rating`
    and rating-3 rows are dropped. The data stays naturally imbalanced: do not subsample.
    Idempotent: if `reviews.csv` already exists, return its path without downloading.
    Writes only under `dest`. Raises `RuntimeError` on a failed or truncated download (do not
    leave a partial file). Import `huggingface_hub` inside the function: the default test run
    must work without it and without the network.
    """
    raise NotImplementedError


def load_reviews(path: Path) -> pd.DataFrame:
    """Read the CSV written by `fetch_dataset` (`text` and `label` columns) into a DataFrame.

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
