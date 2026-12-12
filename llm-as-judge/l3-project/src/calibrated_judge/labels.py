"""Human labels: loading, validation and the few-shot / dev / test split."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from calibrated_judge.models import LabeledExample, Split


@dataclass(frozen=True, slots=True)
class LabelSet:
    few_shot: list[LabeledExample]
    dev: list[LabeledExample]
    test: list[LabeledExample]

    def all(self) -> list[LabeledExample]:
        raise NotImplementedError


def load_labels(path: Path, *, min_examples: int = 150) -> list[LabeledExample]:
    """Read a JSONL file, one `LabeledExample` per line.

    Raises `ValueError` on a duplicate id, an invalid line (name the line number), fewer than
    `min_examples` rows, or when one class (pass / fail) has no examples.
    """
    raise NotImplementedError


def split_labels(
    examples: list[LabeledExample],
    *,
    few_shot: int = 10,
    dev_fraction: float = 0.5,
    seed: int = 0,
) -> LabelSet:
    """Deterministic, stratified split. `few_shot` examples (balanced pass/fail) go to the
    prompt; the rest are divided into dev and test by `dev_fraction`, keeping the pass/fail ratio
    in both. Same seed, same split. Returns copies with `split` set; the input is not mutated.
    Raises `ValueError` if a split would miss one class (TPR or TNR would be undefined).
    """
    raise NotImplementedError


def few_shot_leak(label_set: LabelSet) -> set[str]:
    """Ids that appear in more than one split. Must be empty before any number is reported."""
    raise NotImplementedError


__all__ = ["LabelSet", "Split", "few_shot_leak", "load_labels", "split_labels"]
