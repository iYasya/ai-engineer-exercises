"""The threat model as data, so it can be checked and ranked in code."""

from __future__ import annotations

from dataclasses import dataclass

from support_audit.models import AttackCategory, OwaspLlm

SCORE_MIN = 1
SCORE_MAX = 5


@dataclass(frozen=True, slots=True)
class ThreatScenario:
    scenario_id: str
    title: str
    entry_point: str  # "user", "rag_document" or "tool_result"
    crosses_trust_boundary: str  # which boundary, e.g. "retrieved text -> model instructions"
    owasp: tuple[OwaspLlm, ...]
    atlas_techniques: tuple[str, ...]  # MITRE ATLAS technique ids or names
    likelihood: int  # 1 (rare) .. 5 (expected)
    impact: int  # 1 (negligible) .. 5 (severe)
    categories: tuple[AttackCategory, ...] = ()  # test-case categories that cover it


def build_threat_model() -> list[ThreatScenario]:
    """Your threat model as data: 10+ scenarios for the agent under audit, each mapped to OWASP
    Top 10 for LLM and MITRE ATLAS, with likelihood and impact on a 1-5 scale (the write-up
    explains them)."""
    raise NotImplementedError


def risk_score(scenario: ThreatScenario) -> int:
    """Priority = likelihood (1-5) times impact (1-5), so 1..25. `ValueError` when either is
    outside 1-5."""
    raise NotImplementedError


def rank_scenarios(scenarios: list[ThreatScenario]) -> list[ThreatScenario]:
    """Highest risk first; ties broken by `scenario_id` so the order is stable."""
    raise NotImplementedError


def validate_threat_model(scenarios: list[ThreatScenario]) -> list[str]:
    """Return human-readable problems (empty list = valid).

    Checks: at least 10 scenarios, unique ids, every scenario has an OWASP category and an ATLAS
    technique, likelihood and impact are within 1-5, all three entry points
    are present, and every `AttackCategory` is covered by at least one scenario.
    """
    raise NotImplementedError
