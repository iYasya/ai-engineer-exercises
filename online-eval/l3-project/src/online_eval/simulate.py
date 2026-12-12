"""Step 0: simulated traffic, because a solo learner has no deployed feature and no real users.

A script replays Bitext tickets as requests from synthetic users over 14+ days and generates
explicit and implicit feedback that depends on whether the answer matches the Bitext label.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field

from online_eval.models import FeedbackEvent, FeedbackKind, TraceRecord, Variant

MIN_DAYS = 14


@dataclass(frozen=True)
class Ticket:
    """One Bitext row: the ticket text and its reference label."""

    ticket_id: str
    text: str
    label: str


@dataclass(frozen=True)
class FeedbackRates:
    """Probability of each feedback kind per answer. Wrong answers get negative feedback more
    often than right ones (for example thumbs down 0.20 vs 0.03, regenerate 0.15 vs 0.02,
    escalation 0.10 vs 0.01); thumbs up is the reverse."""

    when_wrong: Mapping[FeedbackKind, float]
    when_right: Mapping[FeedbackKind, float]


@dataclass(frozen=True)
class SimulatedCall:
    """One request: the logged trace (with its variant), the feedback it got, and whether the
    answer matched the Bitext label."""

    trace: TraceRecord
    feedback: list[FeedbackEvent] = field(default_factory=list)
    correct: bool = True


def simulate_traffic(
    tickets: Sequence[Ticket],
    days: int,
    users: int,
    variant_prompts: Mapping[Variant, str],
    feedback_rates: FeedbackRates,
    seed: int = 0,
    *,
    classify: Callable[[str, str], str],
) -> list[SimulatedCall]:
    """Replay `tickets` as requests from `users` synthetic users over `days` days.

    Each user is assigned a variant once (`experiment.assign_variant`) and keeps it on every day.
    `classify(prompt, ticket_text)` returns the label for the variant's prompt: a fake in tests,
    the FastAPI endpoint (Haiku 5.5) in a real run. An answer is correct when it equals
    `Ticket.label`; feedback is drawn from `feedback_rates` accordingly. Timestamps are
    timezone-aware UTC, spread over the days. The same inputs and `seed` give identical output.
    Raises `ValueError` for `days < MIN_DAYS` (14, as the project text asks), `users < 1`, no
    tickets or a missing variant prompt.
    """
    raise NotImplementedError
