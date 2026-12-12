"""Command line entry point: `uv run python -m tabular_classifier.cli config.toml`."""

from __future__ import annotations

import argparse
from collections.abc import Sequence


def build_parser() -> argparse.ArgumentParser:
    """Arguments: positional `config` (TOML path), `--resume`, `--overfit-one-batch`."""
    raise NotImplementedError


def main(argv: Sequence[str] | None = None) -> int:
    """Load the config and run `train` (or `overfit_one_batch`), print the loss curve and the
    device used; after a normal run print the baseline comparison as markdown. Returns the process
    exit code: 0 on success, 2 for a bad config or missing data."""
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
