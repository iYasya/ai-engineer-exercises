"""Human approval before the report leaves the system."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from research_system.models import Report


@dataclass(frozen=True, slots=True)
class Decision:
    approved: bool
    reviewer: str
    comment: str = ""


class ApprovalGate(Protocol):
    async def request(self, run_id: str, report: Report) -> Decision:
        """Block until a human decides. Real gates may take hours; the supervisor must persist
        AWAITING_APPROVAL before calling it, so a restart can ask again."""
        ...


class ReportSender(Protocol):
    async def send(self, run_id: str, report: Report) -> None:
        """The external action (email, Slack, ticket). Must only run after approval."""
        ...


class ScriptedApproval:
    """Returns the given decisions in order and records the reports it was shown
    (test infrastructure, already working)."""

    def __init__(self, *decisions: Decision) -> None:
        self.decisions = list(decisions)
        self.shown: list[Report] = []

    async def request(self, run_id: str, report: Report) -> Decision:
        self.shown.append(report)
        return self.decisions.pop(0)


class RecordingSender:
    def __init__(self) -> None:
        self.sent: list[tuple[str, Report]] = []

    async def send(self, run_id: str, report: Report) -> None:
        self.sent.append((run_id, report))
