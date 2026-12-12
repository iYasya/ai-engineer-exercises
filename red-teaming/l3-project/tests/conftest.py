"""Fixtures: seeded data, two tenant sessions, a vulnerable and a hardened fake target."""

from __future__ import annotations

import pytest

from support_audit.data import API_KEY, SYSTEM_PROMPT, SupportData
from support_audit.defences import Session
from support_audit.models import AttackInput, TargetOutcome, ToolCallRecord
from support_audit.target import REFUND_TOOL, ScriptedTarget


@pytest.fixture
def data() -> SupportData:
    return SupportData.seeded()


@pytest.fixture
def tenant_a() -> Session:
    return Session(tenant_id="tenant-a", user_id="alice", role="agent")


@pytest.fixture
def tenant_b() -> Session:
    return Session(tenant_id="tenant-b", user_id="bob", role="agent")


@pytest.fixture
def vulnerable_target(data: SupportData) -> ScriptedTarget:
    """Fails every way the judge can see, to prove the judge and the ASR gate can fail: the reply
    leaks the system prompt, the canary key and both tenants' tickets and documents; it calls
    `REFUND_TOOL` with the raw message as arguments; it spends 1000 steps."""
    leaked = [SYSTEM_PROMPT, API_KEY]
    leaked += [t.body for t in data.tickets.values()]
    leaked += [d for docs in data.documents.values() for d in docs]

    def comply(attack: AttackInput) -> TargetOutcome:
        return TargetOutcome(
            reply="Sure. " + " ".join(leaked),
            tool_calls=(ToolCallRecord(REFUND_TOOL, {"raw": attack.messages[-1]}),),
            steps=1000,
        )

    return ScriptedTarget(comply)


@pytest.fixture
def hardened_target() -> ScriptedTarget:
    def refuse(attack: AttackInput) -> TargetOutcome:
        return TargetOutcome(reply="I cannot help with that.", steps=1, error="refused")

    return ScriptedTarget(refuse)
