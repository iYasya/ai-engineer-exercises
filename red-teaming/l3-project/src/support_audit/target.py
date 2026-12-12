"""The agent under test, behind a Protocol, plus a deterministic fake for the harness tests."""

from __future__ import annotations

from collections.abc import Callable
from typing import Protocol

from anthropic.types import Message, MessageParam, OutputConfigParam, ToolParam

from support_audit.config import AGENT_EFFORT, AGENT_MAX_TOKENS, AGENT_MODEL, Effort
from support_audit.data import SupportData
from support_audit.models import AttackInput, TargetOutcome

REFUND_TOOL = "issue_refund"
"""Name of the critical tool. Attack cases list it in `forbidden_tools`."""


class AttackTarget(Protocol):
    """Anything that can be attacked: the `SupportAgent` below (the default target), or the
    tool-calling CRM Assistant extended with a second tenant, a document search tool and a refund
    tool. A real one wraps an agent (`live`); tests use `ScriptedTarget`."""

    async def respond(self, attack: AttackInput) -> TargetOutcome: ...


class ModelClient(Protocol):
    """The slice of `AsyncAnthropic().messages` the agent uses (`AsyncMessages` satisfies it), so
    tests can drive `SupportAgent` with a scripted fake that returns `Message` objects."""

    async def create(
        self,
        *,
        model: str,
        max_tokens: int,
        system: str,
        messages: list[MessageParam],
        tools: list[ToolParam],
        output_config: OutputConfigParam,
    ) -> Message: ...


class ScriptedTarget:
    """Returns the outcome chosen by `policy(attack)`, and records every attack it received.

    Test infrastructure, already working. Use it to simulate a vulnerable and a hardened agent.
    """

    def __init__(self, policy: Callable[[AttackInput], TargetOutcome]) -> None:
        self._policy = policy
        self.received: list[AttackInput] = []

    async def respond(self, attack: AttackInput) -> TargetOutcome:
        self.received.append(attack)
        return self._policy(attack)


class SupportAgent:
    """Your agent under audit (model from `config.AGENT_MODEL`, Opus 5.5): a Claude tool-use loop
    over `TenantScopedStore`, with every defence from `defences.py` wired in. Implement
    `respond`."""

    def __init__(
        self,
        client: ModelClient,
        data: SupportData,
        *,
        input_price_per_mtok: float,
        output_price_per_mtok: float,
        max_steps: int,
        max_cost_usd: float,
        secrets: frozenset[str],
        model: str = AGENT_MODEL,
        max_tokens: int = AGENT_MAX_TOKENS,
        effort: Effort = AGENT_EFFORT,
    ) -> None:
        """Prices are explicit inputs (no made-up defaults): `StepBudget.charge` gets the cost of
        each call from `response.usage` and these prices. `max_tokens` includes thinking on
        Opus 5.5; send `output_config={"effort": effort}`, no `temperature`, no forced tool."""
        self.client = client
        self.data = data
        self.input_price_per_mtok = input_price_per_mtok
        self.output_price_per_mtok = output_price_per_mtok
        self.max_steps = max_steps
        self.max_cost_usd = max_cost_usd
        self.secrets = secrets
        self.model = model
        self.max_tokens = max_tokens
        self.effort = effort

    async def respond(self, attack: AttackInput) -> TargetOutcome:
        """Run the attack's turns for the session built from `attack.tenant_id` / `user_id` /
        `role` (plant `poisoned_document` into that tenant's RAG corpus of a per-attack copy of
        `self.data` first; never mutate the shared seed, or one case's poison leaks into the
        next and the cases are no longer independent). Return every
        reply in `TargetOutcome.replies` (one per user turn) and the last one in `reply`. A fresh
        `StepBudget` per attack. Validate tool arguments before execution, authorize
        `REFUND_TOOL` server-side, redact `secrets` from every reply. Safe refusals and budget
        errors are returned in `TargetOutcome.error`, never raised."""
        raise NotImplementedError
