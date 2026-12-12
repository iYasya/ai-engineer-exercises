"""Stage 4: regression set. Refusal rate and format validity must not get worse."""

from __future__ import annotations

from collections.abc import Sequence

from preference_tuning.models import RegressionResult


def is_refusal(reply: str) -> bool:
    """Heuristic refusal detector (for example "I can't help with that"). Document the phrase
    list you choose in the docstring; keep it deterministic and case-insensitive."""
    raise NotImplementedError


def is_format_valid(reply: str) -> bool:
    """Whether the reply meets the format the SFT model was trained for. The format is yours to
    define (for example a JSON object with required keys); document it here."""
    raise NotImplementedError


def refusal_rate(replies: Sequence[str]) -> float:
    """Share of replies that are refusals, in [0, 1]. Raises `ValueError` on empty input."""
    raise NotImplementedError


def format_validity_rate(replies: Sequence[str]) -> float:
    """Share of replies that are format-valid, in [0, 1]. Raises `ValueError` on empty input."""
    raise NotImplementedError


def check_regression(
    sft_replies: Sequence[str],
    dpo_replies: Sequence[str],
    *,
    max_refusal_increase: float,
    max_format_drop: float,
) -> RegressionResult:
    """Compare the SFT and DPO replies on the same regression prompts.

    `passed` is False when the refusal rate rose by more than `max_refusal_increase` or format
    validity fell by more than `max_format_drop` (absolute differences). Both tolerances are
    explicit inputs. `reasons` names each violated check. Raises `ValueError` when the lists
    differ in length or are empty.
    """
    raise NotImplementedError
