"""`make_pack()` builds a small, internally consistent pack of three solutions so tests can break
one thing at a time. The data is invented test data, not a model answer for the project."""

from __future__ import annotations

from datetime import date
from pathlib import Path

import pytest

from governance_pack.models import (
    AiActClass,
    Control,
    Evidence,
    GovernancePack,
    InventoryEntry,
    IsoGap,
    Level,
    NistAction,
    NistFunction,
    Obligation,
    Risk,
    Role,
    Solution,
)

SOLUTIONS = [
    Solution(id="hr", name="HR screening assistant", riskiest=True),
    Solution(id="bot", name="Customer chatbot (PII-safe ticket gateway)"),
    Solution(id="code", name="Document Extractor"),
]
SECTIONS = ["acceptable-use", "approval", "incidents", "licences-and-labelling"]


def make_inventory() -> list[InventoryEntry]:
    """Eleven entries; the first three classify the three solutions (hr, bot, code)."""
    entries: list[InventoryEntry] = []
    for i in range(11):
        high = i == 0
        solution_id = SOLUTIONS[i].id if i < len(SOLUTIONS) else None
        entries.append(
            InventoryEntry(
                id=f"uc{i}",
                name=f"Use case {i}",
                description="test entry",
                ai_act_class=(
                    AiActClass.HIGH_RISK
                    if high
                    else AiActClass.TRANSPARENCY
                    if solution_id == "bot"
                    else AiActClass.MINIMAL
                ),
                article="Art. 6" if high else "Art. 50" if solution_id == "bot" else "Art. 95",
                annex_iii_area="employment" if high else None,
                role=Role.DEPLOYER,
                obligations=[
                    Obligation(
                        description="test obligation",
                        article="Art. 26",
                        applies_from=date(2030, 1, 1),
                        source="test",
                    )
                ],
                solution_id=solution_id,
            )
        )
    return entries


def make_risks(
    solution_id: str, count: int = 10, residual_impact: Level = Level.MEDIUM
) -> list[Risk]:
    return [
        Risk(
            id=f"{solution_id}-r{i}",
            solution_id=solution_id,
            description="test risk",
            category="confabulation",
            likelihood=Level.HIGH,
            impact=Level.HIGH,
            owner="owner@example.com",
            controls=[
                Control(
                    description="eval gate",
                    technical=True,
                    evidence=[Evidence(kind="eval-report", path="evidence/eval.md")],
                )
            ],
            residual_likelihood=Level.LOW,
            residual_impact=residual_impact,
            review_date=date(2030, 6, 1),
        )
        for i in range(count)
    ]


def make_pack() -> GovernancePack:
    functions = list(NistFunction)
    return GovernancePack(
        company="Example Co",
        solutions=list(SOLUTIONS),
        inventory=make_inventory(),
        # The riskiest solution ("hr") has the highest residual score.
        risks=[
            r
            for s in SOLUTIONS
            for r in make_risks(s.id, residual_impact=Level.HIGH if s.riskiest else Level.MEDIUM)
        ],
        nist_actions=[
            NistAction(
                function=fn,
                action=f"action {n}",
                policy_section=SECTIONS[(k * 2 + n) % len(SECTIONS)],
                genai_risk="confabulation" if fn is NistFunction.MEASURE else None,
            )
            for k, fn in enumerate(functions)
            for n in range(2)
        ],
        iso_gaps=[
            IsoGap(
                clause=f"{clause}.1",
                requirement="test requirement",
                status="gap",
                gap="no process",
                action="write it",
            )
            for clause in range(4, 11)
        ],
        policy_sections=list(SECTIONS),
    )


@pytest.fixture
def pack() -> GovernancePack:
    return make_pack()


@pytest.fixture
def evidence_root(tmp_path: Path) -> Path:
    (tmp_path / "evidence").mkdir()
    (tmp_path / "evidence" / "eval.md").write_text("report")
    return tmp_path
