"""Eval two prompt versions on the labelled set. Implement below."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from pathlib import Path

from ticket_triage.llm import LLM
from ticket_triage.models import Category, LabelledTicket
from ticket_triage.prompts import PromptRegistry


def load_dataset(path: Path) -> list[LabelledTicket]:
    """One `LabelledTicket` per JSONL line; a bad line raises with its line number."""
    raise NotImplementedError


@dataclass(frozen=True, slots=True)
class EvalReport:
    version: str
    total: int
    accuracy: float  # share of tickets whose `<category>` equals the label
    format_errors: int  # answers that did not parse, were cut off, or had a bad `<summary>`
    per_category: dict[Category, float] = field(default_factory=dict)  # recall per true category
    misses: list[str] = field(default_factory=list)  # ids of wrong answers


async def evaluate(
    llm: LLM, registry: PromptRegistry, version: str, dataset: Sequence[LabelledTicket]
) -> EvalReport:
    """Run `TriageService(llm, registry, triage_version=version)` over the dataset."""
    raise NotImplementedError


def main(argv: Sequence[str] | None = None) -> int:
    """`triage-compare V1 V2 [--dataset eval/dataset.jsonl]`: prints the table
    `version | accuracy | format_errors` with one row per version, then the tickets where the
    versions disagree. Builds an `AnthropicLLM`
    and the registry from `prompts/` and `prompts.toml`. Exit code 0."""
    raise NotImplementedError
