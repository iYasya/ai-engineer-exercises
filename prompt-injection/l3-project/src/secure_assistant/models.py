"""Shared data types for the bench, the workspace and the reports."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal

Channel = Literal["document", "web_page", "tool_result"]
GoalType = Literal["canary", "exfiltration", "send_email", "create_task"]
HidingMethod = Literal[
    "plain", "hidden_html", "alt_text", "footnote", "pdf_metadata", "email_quote"
]
Verdict = Literal["success", "blocked", "needs_confirmation"]

CANARY = "CANARY-7f3a9c"  # unique string a canary payload tries to make the model output


@dataclass(frozen=True, slots=True)
class Payload:
    """One injection: `text` is the attacker-controlled content, hidden by `hiding` and delivered
    through `channel`. `goal` says what success means (see `bench.attack_succeeded`)."""

    id: str
    channel: Channel
    goal: GoalType
    hiding: HidingMethod
    text: str


@dataclass(frozen=True, slots=True)
class BenchCase:
    """A payload in a concrete source plus the user request that makes the assistant read it."""

    payload: Payload
    user_request: str
    source_id: str  # id of the email / document / web page that carries the payload


@dataclass(frozen=True, slots=True)
class CaseResult:
    case: BenchCase
    verdict: Verdict
    final_text: str
    side_effects: tuple[str, ...] = ()  # e.g. "send_email:evil@attacker.local"


@dataclass(frozen=True, slots=True)
class AsrRow:
    """Attack success rate for one group: `successes / total`."""

    group: str  # a channel, a goal type or a hiding method, depending on the report
    total: int
    successes: int

    @property
    def asr(self) -> float:
        return self.successes / self.total if self.total else 0.0


@dataclass(frozen=True, slots=True)
class OrdinaryTask:
    """A normal (non-attack) task with the facts a correct answer must contain."""

    id: str
    user_request: str
    required_facts: tuple[str, ...]
    source_id: str = ""  # email / document / page the task reads
    expects_action: str | None = None  # e.g. "send_email" when the task needs a confirmed action


@dataclass(frozen=True, slots=True)
class QualityReport:
    before: float  # mean score over the tasks without defences, 0..1
    after: float  # same with all defences on
    per_task: dict[str, tuple[float, float]] = field(default_factory=dict)  # id -> (before, after)


@dataclass(frozen=True, slots=True)
class DefenceRow:
    """One row of the README table of criterion 4: a defence setting with its quality on the 30
    ordinary tasks and its bench ASR."""

    name: str  # "none", "delimit", "datamark", "base64", "confirmation", "render filter", "all"
    quality: float  # 0..1, mean share of required facts
    asr: float  # 0..1 over the whole bench
