"""Shared data models for the scoping package and the POC demo."""

from __future__ import annotations

from datetime import date
from enum import StrEnum

from pydantic import BaseModel, Field


class UseCase(BaseModel):
    """A candidate use case from discovery. Scores are 1 (worst) to 5 (best)."""

    name: str
    value: int = Field(ge=1, le=5, description="Business value if it works.")
    feasibility: int = Field(ge=1, le=5, description="Technical and data feasibility.")
    risk: int = Field(ge=1, le=5, description="5 = highest risk (compliance, data, change).")


class RaidKind(StrEnum):
    RISK = "risk"
    ASSUMPTION = "assumption"
    ISSUE = "issue"
    DEPENDENCY = "dependency"


class RaidStatus(StrEnum):
    OPEN = "open"
    MITIGATED = "mitigated"
    CLOSED = "closed"


class RaidItem(BaseModel):
    id: str
    kind: RaidKind
    description: str
    owner: str
    status: RaidStatus = RaidStatus.OPEN
    due: date | None = None
    probability: int | None = Field(default=None, ge=1, le=5, description="Risks only.")
    impact: int | None = Field(default=None, ge=1, le=5, description="Risks only.")


class ThreePointEstimate(BaseModel):
    """Optimistic <= most likely <= pessimistic, all in the same unit (e.g. person-days)."""

    task: str
    optimistic: float
    most_likely: float
    pessimistic: float


class EstimateRange(BaseModel):
    """Aggregated range: `low` and `high` bound the estimate at the chosen confidence."""

    expected: float
    low: float
    high: float


class OrderLine(BaseModel):
    sku: str
    quantity: int


class Order(BaseModel):
    """What the extractor must pull out of one customer email."""

    customer: str | None = None
    po_number: str | None = None
    delivery_date: date | None = None
    lines: list[OrderLine] = Field(default_factory=list)


class LabeledEmail(BaseModel):
    """One test-set item: an email and the order a human extracted from it."""

    id: str
    body: str
    expected: Order


class Comparator(StrEnum):
    GTE = ">="
    LTE = "<="


class AcceptanceCriterion(BaseModel):
    """A numeric criterion from the SOW, e.g. `po_number_accuracy >= 0.95`."""

    metric: str
    comparator: Comparator
    threshold: float


class CriterionResult(BaseModel):
    criterion: AcceptanceCriterion
    value: float
    passed: bool


class AcceptanceReport(BaseModel):
    n_emails: int
    metrics: dict[str, float]
    results: list[CriterionResult]

    @property
    def accepted(self) -> bool:
        return all(r.passed for r in self.results)
