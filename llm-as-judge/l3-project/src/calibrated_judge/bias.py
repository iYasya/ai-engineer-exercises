"""Bias report: position (flip rate in the pairwise judge) and length (verbosity).

Two numbers go in the report, before and after each mitigation: the share of verdicts that flip
when the pairwise judge sees the two answers in swapped order (`flip_rate`), and the share of
verdicts that flip to pass when an answer is padded by +50% with no new information
(`flipped_to_pass / n`)."""

from __future__ import annotations

from dataclasses import dataclass

from calibrated_judge.judge import Judge, PairwiseJudge
from calibrated_judge.models import LabeledExample


@dataclass(frozen=True, slots=True)
class PositionBiasReport:
    n_pairs: int
    flip_rate: float  # share of pairs whose winner changed when the order was swapped
    first_position_rate: float  # share of all verdicts that picked the answer shown first
    consistent_winners: dict[
        str, int
    ]  # {"a": .., "b": .., "tie": ..} after counting only consistent


@dataclass(frozen=True, slots=True)
class LengthSensitivity:
    n: int
    pass_rate_original: float
    pass_rate_padded: float  # same answers plus filler with no new information
    flipped_to_pass: int  # fail -> pass after padding (the length-sensitivity share is this / n)
    flipped_to_fail: int  # pass -> fail after padding


def pad_with_filler(text: str, *, factor: float = 1.5) -> str:
    """Make `text` about `factor` times longer with generic filler that adds no information
    (deterministic, no LLM). The original text must remain intact inside the result."""
    raise NotImplementedError


def measure_position_bias(
    judge: PairwiseJudge, pairs: list[tuple[str, str, str, str]]
) -> PositionBiasReport:
    """`pairs` are `(pair_id, question, answer_a, answer_b)`. Grades each in both orders."""
    raise NotImplementedError


def measure_length_sensitivity(
    judge: Judge, examples: list[LabeledExample], *, factor: float = 1.5
) -> LengthSensitivity:
    """Grade each example's output as is and padded with `pad_with_filler`; compare."""
    raise NotImplementedError


def bias_report_markdown(
    before: tuple[PositionBiasReport, LengthSensitivity],
    after: tuple[PositionBiasReport, LengthSensitivity],
    mitigations: list[str],
) -> str:
    """The bias section: position flip rate, first-position rate and length sensitivity measured
    `before` the mitigations and `after` them (same pairs and examples, the mitigated judge), the
    list of `mitigations` applied, and the change of each number. Raises `ValueError` when
    `mitigations` is empty or `before` and `after` were measured on a different `n`."""
    raise NotImplementedError
