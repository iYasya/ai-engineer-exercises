"""CI regression gate: fail when nDCG@10 falls too far below the committed baseline."""

from __future__ import annotations

from collections.abc import Sequence


def check_regression(baseline_ndcg: float, current_ndcg: float, max_drop: float) -> None:
    """Raise `RegressionError` when `baseline_ndcg - current_ndcg > max_drop` (absolute drop).
    A drop exactly equal to `max_drop` passes. Raises `ValueError` for a negative `max_drop`."""
    raise NotImplementedError


class RegressionError(Exception):
    """nDCG@10 dropped by more than the allowed threshold."""


def main(argv: Sequence[str] | None = None) -> int:
    """`python -m retrieval_lab.ci_gate --baseline data/baseline.json --max-drop 0.02`.

    Runs the offline evaluation on the in-memory fakes, compares with the baseline file and
    returns 0 (ok) or 1 (regression). Must not need a database or network."""
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
