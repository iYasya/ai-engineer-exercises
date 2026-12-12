"""Run limits and loop control."""

from __future__ import annotations

from dataclasses import dataclass

from support_agent.models import AgentState, StopReason


@dataclass(frozen=True, slots=True)
class Budget:
    max_steps: int = 12
    max_tokens: int = 20_000
    max_repeats: int = 3  # the same call with the same arguments this many times means `stuck`


def canonical_call(node: str, args: dict[str, object]) -> str:
    """A stable string for `call_log`: same node and same args always give the same string,
    whatever the dict key order."""
    raise NotImplementedError


def check_limits(state: AgentState, budget: Budget) -> StopReason | None:
    """The stop reason to apply before running the next node, or None to continue.
    Steps reaching `max_steps` -> "step_limit"; tokens reaching `max_tokens` -> "token_limit";
    the last `max_repeats` entries of `call_log` identical -> "stuck". Check order is yours to
    choose, but it must be deterministic and documented here."""
    raise NotImplementedError
