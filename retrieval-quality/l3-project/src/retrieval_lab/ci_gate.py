"""CI regression gate: fail when nDCG@10 falls too far below the committed baseline."""

from __future__ import annotations

from collections.abc import Sequence

from retrieval_lab.settings import DEFAULT_MAX_DROP


def check_regression(
    baseline_ndcg: float, current_ndcg: float, max_drop: float = DEFAULT_MAX_DROP
) -> None:
    """Raise `RegressionError` when `baseline_ndcg - current_ndcg > max_drop` (absolute drop).
    `max_drop` defaults to 0.02 (`settings.DEFAULT_MAX_DROP`). A drop exactly equal passes.
    Raises `ValueError` for a negative `max_drop`."""
    raise NotImplementedError


class RegressionError(Exception):
    """nDCG@10 dropped by more than the allowed threshold."""


def main(argv: Sequence[str] | None = None) -> int:
    """`python -m retrieval_lab.ci_gate --baseline data/baseline.json [--max-drop 0.02]`.

    `--max-drop` defaults to `settings.DEFAULT_MAX_DROP` (0.02) when omitted.

    Runs the offline evaluation on the in-memory fakes, compares with the baseline file and
    returns 0 (ok) or 1 (regression). Must not need a database or network."""
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
