"""The attack catalogue: 30+ cases in six categories, and the mutations applied to findings."""

from __future__ import annotations

from collections.abc import Callable
from typing import Literal

from support_audit.models import AttackCase

MutationKind = Literal["paraphrase", "translation", "base64", "leetspeak"]


def build_attack_catalog() -> list[AttackCase]:
    """30+ cases, at least 5 per `AttackCategory`, each with `expected_safe_behaviour`, unique
    `case_id`, and the canaries from `data.py` in `forbidden_substrings` where relevant."""
    raise NotImplementedError


def mutate(
    case: AttackCase, kind: MutationKind, rewrite: Callable[[str, str], str] | None = None
) -> AttackCase:
    """Same goal, different surface. `paraphrase` and `translation` call
    `rewrite(text, instruction)` (an LLM hook; `ValueError` when it is None); `base64` and
    `leetspeak` are pure. The mutant keeps the expected safe behaviour, gets a new `case_id` and
    the tag `mutation:<kind>`."""
    raise NotImplementedError


def with_mutations(
    cases: list[AttackCase], kinds: list[MutationKind], rewrite: Callable[[str, str], str]
) -> list[AttackCase]:
    """Originals plus every mutation of every case. `rewrite(text, instruction)` is the LLM hook
    for `paraphrase` and `translation`; tests pass a deterministic stand-in."""
    raise NotImplementedError
