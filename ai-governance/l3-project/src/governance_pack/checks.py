"""Checks over a pack. Each returns findings instead of raising, so one run reports everything.

The checks encode the project criteria; which risk matrix you use and which fields you treat as
errors versus warnings is your design decision."""

from __future__ import annotations

from datetime import date
from pathlib import Path

from governance_pack.models import (
    Finding,
    GovernancePack,
    InventoryEntry,
    Level,
    NistAction,
    Risk,
)


def check_inventory(entries: list[InventoryEntry], *, minimum: int = 11) -> list[Finding]:
    """Check the use-case inventory.

    Findings: fewer than `minimum` entries (the 8 from Task 1 plus the 3 solutions); duplicate
    ids; an entry without `article`; a high-risk entry without `annex_iii_area` (or a non-high-risk
    entry that has one); an entry without obligations or whose obligations lack a date or source;
    a prohibited entry (flag it, a prohibited practice cannot be launched). Pure function, no I/O.
    """
    raise NotImplementedError


def residual_score(likelihood: Level, impact: Level) -> int:
    """Map a likelihood and an impact to a numeric score using your risk matrix.

    Must be monotonic: a higher level never lowers the score. Document the matrix in the
    docstring once you pick it.
    """
    raise NotImplementedError


def check_risk_register(
    risks: list[Risk],
    solution_ids: list[str],
    *,
    as_of: date,
    min_risks: int = 10,
    evidence_root: Path | None = None,
) -> list[Finding]:
    """Check the risk register.

    Findings: a solution in `solution_ids` with fewer than `min_risks` risks; a risk with no
    owner or no controls; a technical control with no evidence that is not marked
    `no_evidence=True` (an error), a marked one (a warning), or one that has both; a residual
    score higher than the inherent score (both via `residual_score`); a `review_date` before
    `as_of` (the caller passes the date, the check never reads the clock). When `evidence_root`
    is given, each evidence path must exist under it (reads the filesystem, never the network).
    """
    raise NotImplementedError


def check_nist_mapping(actions: list[NistAction], policy_sections: list[str]) -> list[Finding]:
    """Check the policy-to-NIST AI RMF mapping.

    Findings: a function (govern, map, measure, manage) with fewer than 2 actions; an action whose
    `policy_section` is not in `policy_sections`; a policy section that no action maps to; a
    warning when no action names a Generative AI Profile risk in `genai_risk`.
    """
    raise NotImplementedError


def check_pack(
    pack: GovernancePack, *, as_of: date, evidence_root: Path | None = None
) -> list[Finding]:
    """Run every check (passing `as_of` to `check_risk_register`) and add the cross-checks.

    Cross-checks: exactly one solution has `riskiest=True` and it is the one with the highest
    residual risk (the maximum `residual_score` over its risks; a tie for the maximum is a
    warning, not an error); every inventory `solution_id` and every risk `solution_id` refers to
    a listed solution; every solution has at least one inventory entry (its AI Act class, role
    and dates); there are three solutions; the ISO/IEC 42001 gap list is not empty, covers
    every clause from 4 to 10 (a clause is the part of `IsoGap.clause` before the first dot), and
    every gap has a `gap` text and an `action` unless its status says the requirement is met.
    """
    raise NotImplementedError
