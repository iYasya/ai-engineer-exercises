"""Download the dataset into ./data (run: `uv run python scripts/fetch_data.py`)."""

from __future__ import annotations

from review_classifier.data import DEFAULT_DATA_DIR, fetch_dataset


def main() -> None:
    print(fetch_dataset(DEFAULT_DATA_DIR))  # TODO: also run the pipeline end to end here


if __name__ == "__main__":
    main()
