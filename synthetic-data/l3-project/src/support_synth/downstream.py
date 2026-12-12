"""A simple downstream task for criterion 4: TF-IDF + logistic regression on `category`.

Needs the optional `downstream` extra (`uv sync --extra downstream`); scikit-learn is imported
lazily so the default install and the default tests do not need it.
"""

from __future__ import annotations

from collections.abc import Sequence

from support_synth.models import Example


class TfidfLogRegTask:
    """`DownstreamTask` (see `compare.py`): a TF-IDF + logistic regression classifier that
    predicts `Example.category` from `Example.question`.

    `heldout` is the held-out set of 500 real Bitext questions (never part of any training set).
    """

    def __init__(self, heldout: Sequence[Example]) -> None:
        self.heldout = heldout

    def score(self, train: Sequence[Example], seed: int) -> float:
        """Fit on `train` with `random_state=seed` and return the macro F1 on `heldout`.
        Raises `ValueError` when `train` is empty or `heldout` overlaps `train` by question text.
        """
        raise NotImplementedError
