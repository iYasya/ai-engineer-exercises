"""Stage 3: pairwise win rate against the SFT model, with a bootstrap CI and length change."""

from __future__ import annotations

from collections.abc import Mapping, Sequence

from preference_tuning.clients import PairJudge
from preference_tuning.models import (
    Comparison,
    ConfidenceInterval,
    Message,
    Verdict,
    WinRateReport,
)


def compare_position_swapped(
    prompt_id: str,
    prompt: list[Message],
    dpo_reply: str,
    sft_reply: str,
    judge: PairJudge,
) -> Comparison:
    """Judge the two replies twice, once in each order, and record both verdicts as stored
    (`verdict_dpo_first` is about order DPO/SFT, `verdict_sft_first` about order SFT/DPO)."""
    raise NotImplementedError


def outcome(comparison: Comparison) -> float:
    """Score for DPO from one comparison: 1.0 when both orders pick DPO, 0.0 when both pick SFT,
    0.5 for a tie or when the two orders disagree (position bias)."""
    raise NotImplementedError


def bootstrap_ci(
    outcomes: Sequence[float], *, n_resamples: int = 2000, level: float = 0.95, seed: int = 0
) -> ConfidenceInterval:
    """Percentile bootstrap CI of the mean outcome. Deterministic for a given seed. Raises
    `ValueError` for an empty input or a level outside (0, 1). A constant input gives a
    zero-width interval."""
    raise NotImplementedError


def win_rate_report(
    comparisons: Sequence[Comparison],
    *,
    length_tolerance: float = 0.1,
    seed: int = 0,
) -> WinRateReport:
    """Build the report: mean outcome with CI, mean reply length (characters) of SFT and DPO,
    the number of prompts whose two verdicts disagreed, and the win rate restricted to comparisons
    whose lengths differ by at most `length_tolerance` (relative to the longer reply), or `None`
    when none qualify. Raises `ValueError` on empty input."""
    raise NotImplementedError


def generate_comparisons(
    prompts: Mapping[str, list[Message]],
    dpo_replies: Mapping[str, str],
    sft_replies: Mapping[str, str],
    judge: PairJudge,
) -> list[Comparison]:
    """Compare on every prompt id present in all three mappings (held-out prompts only; the
    caller guarantees they were not used for pair building). Sorted by prompt id."""
    raise NotImplementedError


def count_verdicts(comparisons: Sequence[Comparison]) -> dict[Verdict, int]:
    """How often the DPO-first order produced "a", "b" and "tie": a position-bias diagnostic."""
    raise NotImplementedError
