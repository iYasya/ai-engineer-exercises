"""A judge filter that is calibrated before it is trusted (criterion 2)."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from support_synth.client import LLMClient
from support_synth.models import Example, JudgeVerdict

MIN_TPR = 0.8
MIN_TNR = 0.8
MIN_LABELS = 50  # hand labels needed to trust a calibration


def parse_verdict(raw: str) -> JudgeVerdict:
    """Parse `{"critique": ..., "pass": bool}`, bare or inside a code fence. Raises `ValueError`
    on anything else (empty, a non-boolean `pass`, a missing or empty critique)."""
    raise NotImplementedError


@dataclass(frozen=True, slots=True)
class LabeledExample:
    """A hand-labelled example used to calibrate the judge (kept apart from the review sample)."""

    example: Example
    good: bool


@dataclass(frozen=True, slots=True)
class Calibration:
    tpr: float  # good examples the judge passes
    tnr: float  # bad examples the judge rejects
    n_good: int
    n_bad: int

    def meets(self, min_tpr: float = MIN_TPR, min_tnr: float = MIN_TNR) -> bool:
        """True when both rates reach their thresholds (defaults 0.8 / 0.8, the project bar)."""
        raise NotImplementedError


class SupportJudge:
    def __init__(self, client: LLMClient, model: str, prompt_version: str) -> None:
        self.client = client
        self.model = model
        self.prompt_version = prompt_version

    def judge(self, example: Example) -> JudgeVerdict:
        """Grade one example (critique first, then the verdict). Retries once on an invalid
        reply, then raises `ValueError`."""
        raise NotImplementedError

    def calibrate(self, labeled: Sequence[LabeledExample]) -> Calibration:
        """TPR/TNR of the judge against the human labels. Raises `ValueError` when either class
        is empty (a rate over zero examples is meaningless) or there are fewer than `MIN_LABELS`
        labels in total."""
        raise NotImplementedError


class UncalibratedJudgeError(Exception):
    """The judge missed the calibration thresholds, so it must not filter the dataset."""
