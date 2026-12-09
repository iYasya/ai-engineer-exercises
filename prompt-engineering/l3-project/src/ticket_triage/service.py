"""Classify and summarise a ticket with the active prompt versions. Implement below."""

from __future__ import annotations

import logging

from ticket_triage.llm import LLM
from ticket_triage.models import Category, Priority, Ticket, TriageResult
from ticket_triage.prompts import PromptRegistry

logger = logging.getLogger(__name__)


class AnswerFormatError(Exception):
    """The model's answer has no valid answer tag."""


def parse_triage(answer: str) -> tuple[Category, Priority]:
    """Read `<category>` and `<priority>`; `AnswerFormatError` if either is missing or invalid."""
    raise NotImplementedError


def parse_summary(answer: str) -> str:
    """Read `<summary>`; `AnswerFormatError` if missing."""
    raise NotImplementedError


class TriageService:
    def __init__(
        self, llm: LLM, registry: PromptRegistry, *, triage_version: str | None = None
    ) -> None:
        """`triage_version` overrides the active version (used by the comparison script)."""
        self.llm = llm
        self.registry = registry
        self.triage_version = triage_version

    async def triage(self, ticket: Ticket) -> TriageResult:
        """Render both prompts, call the model, parse; log `name@version` of each prompt used."""
        raise NotImplementedError
