"""The filtering pipeline and its per-stage report (criteria 2 and 3)."""

from __future__ import annotations

from collections.abc import Sequence

from pydantic import BaseModel, Field

from support_synth.judge_filter import Calibration, SupportJudge
from support_synth.models import Example, FilterStat


class PipelineReport(BaseModel):
    config_hash: str
    generated: int
    target: int
    stages: list[FilterStat] = Field(default_factory=list)

    @property
    def final(self) -> int:
        raise NotImplementedError


def run_pipeline(
    examples: Sequence[Example],
    *,
    config_hash: str,
    target: int,
    heldout_questions: Sequence[str],
    judge: SupportJudge,
    calibration: Calibration,
    dedup_threshold: float = 0.8,
    min_tpr: float = 0.85,
    min_tnr: float = 0.85,
) -> tuple[list[Example], PipelineReport]:
    """Stages in order: exact+near dedup, held-out overlap, judge. Each stage appends a
    `FilterStat`.

    The judge must be calibrated: `calibration` is the result of `judge.calibrate(...)` on the
    labelled set (computed by the caller; this function does not call the model for it). If
    `calibration.meets(min_tpr, min_tnr)` is false, raise `UncalibratedJudgeError` before any
    stage runs, so no judge call is spent. A judge error on one example drops it with reason
    `judge_error` instead of aborting the run. Finishes with `assert_no_overlap`."""
    raise NotImplementedError
