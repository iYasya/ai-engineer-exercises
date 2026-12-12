"""Deterministic fakes (test infrastructure, already working). No network, no real LLM."""

from __future__ import annotations

import asyncio
import json
from collections.abc import AsyncIterator, Sequence
from dataclasses import dataclass, field
from importlib.resources import files

from reply_drafter.models import Draft, SentReply, Source, Ticket
from reply_drafter.ports import GuardrailVerdict


@dataclass(frozen=True)
class Pause:
    """A script step: wait `seconds` before the next step (use it to test Stop and timeouts)."""

    seconds: float


Step = str | Pause | Exception


@dataclass
class ScriptedDraftModel:
    """Plays `script` in order: `str` is a chunk, `Pause` sleeps, an `Exception` is raised.
    `closed` counts streams whose provider request was torn down (generator finalised), whether
    by exhaustion, an error, `aclose()` or task cancellation."""

    script: Sequence[Step] = ()
    started: int = 0
    closed: int = 0
    seen_source_ids: list[str] = field(default_factory=list)

    async def _run(self, sources: Sequence[Source]) -> AsyncIterator[str]:
        self.started += 1
        self.seen_source_ids = [s.id for s in sources]
        try:
            for step in self.script:
                if isinstance(step, Pause):
                    await asyncio.sleep(step.seconds)
                elif isinstance(step, Exception):
                    raise step
                else:
                    yield step
        finally:
            self.closed += 1

    def stream(self, ticket: Ticket, sources: Sequence[Source]) -> AsyncIterator[str]:
        return self._run(sources)


@dataclass
class FakeRetriever:
    """Returns passages whose title or text shares a word with the query (case-insensitive)."""

    passages: Sequence[Source] = ()

    async def search(self, query: str, limit: int = 3) -> list[Source]:
        words = {w.strip(".,?!").lower() for w in query.split()}
        hits = [
            p
            for p in self.passages
            if words & {w.strip(".,?!").lower() for w in f"{p.title} {p.passage}".split()}
        ]
        return hits[:limit]


@dataclass
class FakeGuardrail:
    blocked_terms: Sequence[str] = ()

    def check(self, text: str) -> GuardrailVerdict:
        for term in self.blocked_terms:
            if term.lower() in text.lower():
                return GuardrailVerdict(allowed=False, reason=f"contains {term!r}")
        return GuardrailVerdict(allowed=True)


@dataclass
class FakeHelpdesk:
    tickets: dict[str, Ticket] = field(default_factory=dict)
    outbox: list[SentReply] = field(default_factory=list)

    async def get_ticket(self, ticket_id: str) -> Ticket:
        return self.tickets[ticket_id]

    async def send_reply(self, reply: SentReply) -> None:
        self.outbox.append(reply)

    @classmethod
    def seeded(cls) -> FakeHelpdesk:
        """The tickets from `data/tickets.json`; `t1` is the duplicate-charge refund ticket."""
        return cls(tickets={t.id: t for t in load_tickets()})


@dataclass
class InMemoryDraftStore:
    drafts: dict[str, Draft] = field(default_factory=dict)
    snapshots: dict[str, list[str]] = field(default_factory=dict)

    def save(self, draft: Draft) -> None:
        self.drafts[draft.id] = draft.model_copy(deep=True)

    def get(self, draft_id: str) -> Draft:
        return self.drafts[draft_id].model_copy(deep=True)

    def push_snapshot(self, draft_id: str, text: str) -> None:
        self.snapshots.setdefault(draft_id, []).append(text)

    def pop_snapshot(self, draft_id: str) -> str | None:
        stack = self.snapshots.get(draft_id)
        return stack.pop() if stack else None


def load_tickets() -> list[Ticket]:
    """The 20 helpdesk tickets from `data/tickets.json`. The rows shipped are realistic
    stand-ins in the style of Bitext customer-support rows; replace them with 20 rows exported
    from the Bitext customer-support dataset if you want."""
    raw = files("reply_drafter").joinpath("data/tickets.json").read_text(encoding="utf-8")
    return [Ticket.model_validate(row) for row in json.loads(raw)]


def load_kb() -> tuple[Source, ...]:
    """The FAQ passages from `data/faq.json` (5-10 documents the drafts are grounded on)."""
    raw = files("reply_drafter").joinpath("data/faq.json").read_text(encoding="utf-8")
    return tuple(Source.model_validate(row) for row in json.loads(raw))


KB = load_kb()
