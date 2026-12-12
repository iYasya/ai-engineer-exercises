"""Use case prioritisation matrix."""

from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel

from poc_scoping.models import UseCase


class Weights(BaseModel):
    """Explicit weights supplied by the learner and justified in the discovery notes."""

    value: float
    feasibility: float
    risk: float


class RankedUseCase(BaseModel):
    use_case: UseCase
    score: float
    rank: int


def rank_use_cases(use_cases: list[UseCase], weights: Weights) -> list[RankedUseCase]:
    """Score each use case (value and feasibility count for, risk against) and rank them.

    Returns the list sorted by score descending; `rank` starts at 1. Ties share a rank and keep
    input order. Raises `ValueError` for fewer than 5 use cases (the project asks for 5+),
    duplicate names or all-zero weights.
    """
    raise NotImplementedError


class Quadrant(StrEnum):
    """Cells of the 2x2 value / feasibility matrix."""

    QUICK_WIN = "quick_win"  # high value, high feasibility: POC candidates
    STRATEGIC = "strategic"  # high value, low feasibility
    FILL_IN = "fill_in"  # low value, high feasibility
    AVOID = "avoid"  # low value, low feasibility


def place_on_matrix(
    use_cases: list[UseCase], value_cut: float, feasibility_cut: float
) -> dict[str, Quadrant]:
    """Place each use case (by name) on the 2x2 matrix.

    A score `>=` its cut counts as high. The cuts are explicit inputs justified in the
    discovery notes. Raises `ValueError` for duplicate names.
    """
    raise NotImplementedError
