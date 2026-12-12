"""Data model of the governance pack. The pack itself (the filled-in JSON and the documents) is
your work; these models say what a complete one contains."""

from __future__ import annotations

from datetime import date
from enum import StrEnum

from pydantic import BaseModel, Field


class AiActClass(StrEnum):
    PROHIBITED = "prohibited"
    HIGH_RISK = "high_risk"
    TRANSPARENCY = "transparency"
    MINIMAL = "minimal"


class Role(StrEnum):
    PROVIDER = "provider"
    DEPLOYER = "deployer"
    IMPORTER = "importer"
    DISTRIBUTOR = "distributor"


class NistFunction(StrEnum):
    GOVERN = "govern"
    MAP = "map"
    MEASURE = "measure"
    MANAGE = "manage"


class Level(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class Severity(StrEnum):
    ERROR = "error"
    WARNING = "warning"


class Obligation(BaseModel):
    """One obligation that follows from the company's role, with the date it applies.

    `applies_from` is copied from the Commission's current timeline; `source` is the URL or
    article you checked it against."""

    description: str
    article: str
    applies_from: date
    source: str


class InventoryEntry(BaseModel):
    """One AI use case. `article` is the article that drives the class (for example the Art. 6
    reference); `annex_iii_area` is required for high-risk entries and empty otherwise."""

    id: str
    name: str
    description: str
    ai_act_class: AiActClass
    article: str
    annex_iii_area: str | None = None
    role: Role
    obligations: list[Obligation] = Field(default_factory=list)
    solution_id: str | None = None


class Evidence(BaseModel):
    """A pointer to proof that a control works: an eval report, a test, a log query."""

    kind: str
    path: str


class Control(BaseModel):
    description: str
    technical: bool
    evidence: list[Evidence] = Field(default_factory=list)


class Risk(BaseModel):
    id: str
    solution_id: str
    description: str
    category: str
    likelihood: Level
    impact: Level
    owner: str
    controls: list[Control]
    residual_likelihood: Level
    residual_impact: Level
    review_date: date


class NistAction(BaseModel):
    function: NistFunction
    action: str
    policy_section: str
    genai_risk: str | None = None


class IsoGap(BaseModel):
    clause: str
    requirement: str
    status: str
    gap: str | None = None


class Solution(BaseModel):
    id: str
    name: str
    riskiest: bool = False


class GovernancePack(BaseModel):
    company: str
    solutions: list[Solution]
    inventory: list[InventoryEntry]
    risks: list[Risk]
    nist_actions: list[NistAction]
    iso_gaps: list[IsoGap]
    policy_sections: list[str] = Field(default_factory=list)


class Finding(BaseModel):
    """One problem found by a check. `subject` is the id of the entry, risk or action."""

    severity: Severity
    subject: str
    message: str
