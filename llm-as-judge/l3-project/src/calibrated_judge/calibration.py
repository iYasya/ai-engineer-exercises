"""Calibration of a judge against human labels on a held-out split."""

from __future__ import annotations

from dataclasses import dataclass

from calibrated_judge.judge import Judge
from calibrated_judge.metrics import Confusion, Interval
from calibrated_judge.models import Grade, LabeledExample


@dataclass(frozen=True, slots=True)
class CalibrationReport:
    n: int
    confusion: Confusion
    tpr: Interval
    tnr: Interval
    threshold: float
    judge_prompt_version: str
    judge_model: str
    grades: list[Grade]

    @property
    def meets_threshold(self) -> bool:
        """True only if the point estimates of both TPR and TNR are >= `threshold`.
        (The lower CI bounds are reported next to it, not hidden.)"""
        raise NotImplementedError

    def to_markdown(self) -> str:
        """The calibration section of the report: counts, TPR and TNR with CIs, threshold,
        pass/fail, prompt version and model."""
        raise NotImplementedError


def calibrate(
    judge: Judge,
    examples: list[LabeledExample],
    *,
    threshold: float = 0.85,
    resamples: int = 2000,
    seed: int = 0,
) -> CalibrationReport:
    """Grade `examples` and compare with `human_pass`.

    Raises `ValueError` if any example is not in the test split (iterate on dev with
    your own helper; the final report must be on test only).
    """
    raise NotImplementedError


def corrected_pass_rate(raw_rate: float, tpr: float, tnr: float) -> float:
    """Rogan-Gladen: `(p + TNR - 1) / (TPR + TNR - 1)`, clipped to [0, 1].
    Raises `ValueError` when `TPR + TNR <= 1` (the judge is no better than a coin)."""
    raise NotImplementedError
