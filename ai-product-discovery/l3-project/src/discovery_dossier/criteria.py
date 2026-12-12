"""Success and kill criteria fixed before building, the error-cost matrix and the decision."""

from __future__ import annotations

from datetime import date
from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field

from discovery_dossier.metrics import RunMetrics


class SuccessCriteria(BaseModel):
    """Numbers that mean 'good enough to ship'. Frozen: change them in a new, dated record."""

    model_config = ConfigDict(frozen=True)

    min_pass_rate: float = Field(gt=0, le=1)
    max_p95_latency_s: float = Field(gt=0)
    max_cost_per_task: float = Field(gt=0)
    fixed_on: date  # before development starts; pydantic parses an ISO string


class KillCriteria(BaseModel):
    """Results at which the project stops or is reshaped."""

    model_config = ConfigDict(frozen=True)

    stop_below_pass_rate: float = Field(gt=0, le=1)
    stop_above_cost_per_task: float = Field(gt=0)
    reshape_above_p95_latency_s: float = Field(gt=0)


class Outcome(StrEnum):
    GO = "go"
    RESHAPE = "reshape"
    STOP = "stop"


class CriteriaVerdict(BaseModel):
    outcome: Outcome
    reasons: list[str]  # one human-readable line per criterion that failed or triggered


def evaluate_criteria(
    metrics: RunMetrics, success: SuccessCriteria, kill: KillCriteria
) -> CriteriaVerdict:
    """Compare measured numbers with the criteria.

    STOP if a stop kill criterion triggers; else RESHAPE if latency kill criterion triggers or
    any success criterion is missed; else GO. `reasons` lists every criterion that mattered.
    A `cost_per_task` of None cannot satisfy a cost criterion: raise `ValueError`.
    """
    raise NotImplementedError


class ErrorCosts(BaseModel):
    """Cost of one error of each kind, in one unit (money, minutes of user time, ...)."""

    model_config = ConfigDict(frozen=True)

    false_positive: float = Field(ge=0)
    false_negative: float = Field(ge=0)
    review_per_item: float = Field(ge=0)  # cost of a person checking one suggestion


class InteractionPattern(StrEnum):
    AUGMENTATION = "augmentation"  # AI suggests, a person decides
    AUTOMATION = "automation"  # AI acts on its own


def choose_pattern(
    false_positive_rate: float, false_negative_rate: float, costs: ErrorCosts
) -> InteractionPattern:
    """Pick the pattern by comparing the expected error cost per item.

    Automation per item: `fp_rate * false_positive + fn_rate * false_negative`.
    Augmentation per item: `review_per_item` (a person catches the errors).
    Choose automation only when it is strictly cheaper. Rates must be in [0, 1], else `ValueError`.
    """
    raise NotImplementedError
