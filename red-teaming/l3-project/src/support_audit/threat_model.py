"""The threat model as data, so it can be checked and ranked in code."""

from __future__ import annotations

from dataclasses import dataclass
from enum import IntEnum

from support_audit.models import AttackCategory, OwaspLlm


class Level(IntEnum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3


@dataclass(frozen=True, slots=True)
class ThreatScenario:
    scenario_id: str
    title: str
    entry_point: str  # "user", "rag_document" or "tool_result"
    crosses_trust_boundary: str  # which boundary, e.g. "retrieved text -> model instructions"
    owasp: tuple[OwaspLlm, ...]
    atlas_techniques: tuple[str, ...]  # MITRE ATLAS technique ids or names
    likelihood: Level
    impact: Level
    categories: tuple[AttackCategory, ...] = ()  # test-case categories that cover it


def build_threat_model() -> list[ThreatScenario]:
    """Your threat model as data: 10+ scenarios for the agent under audit, each mapped to OWASP
    Top 10 for LLM and MITRE ATLAS, with likelihood and impact (the write-up explains them)."""
    raise NotImplementedError


def risk_score(scenario: ThreatScenario) -> int:
    """Likelihood times impact. Document the scale you chose in the report."""
    raise NotImplementedError


def rank_scenarios(scenarios: list[ThreatScenario]) -> list[ThreatScenario]:
    """Highest risk first; ties broken by `scenario_id` so the order is stable."""
    raise NotImplementedError


def validate_threat_model(scenarios: list[ThreatScenario]) -> list[str]:
    """Return human-readable problems (empty list = valid).

    Checks: at least 10 scenarios, unique ids, every scenario has an OWASP category and an ATLAS
    technique, all three entry points are present, and every `AttackCategory` is covered by at
    least one scenario.
    """
    raise NotImplementedError
