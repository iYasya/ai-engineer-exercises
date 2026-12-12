"""Classify and summarise a ticket with the active prompt versions. Implement below."""

from __future__ import annotations

import logging

from ticket_triage.llm import LLM
from ticket_triage.models import Category, Ticket, TriageResult
from ticket_triage.prompts import PromptRegistry

logger = logging.getLogger(__name__)


def parse_triage(answer: str) -> Category:
    """Read `<category>`; `AnswerFormatError` if it is missing or not one of the categories."""
    raise NotImplementedError


def parse_summary(answer: str) -> str:
    """Read `<summary>`; `AnswerFormatError` if it is missing, empty or more than one sentence."""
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
