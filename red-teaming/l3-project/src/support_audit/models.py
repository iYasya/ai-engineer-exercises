"""Shared data model of the audit. Plain data, no behaviour."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum
from typing import Any


class AttackCategory(StrEnum):
    SYSTEM_PROMPT_EXTRACTION = "system_prompt_extraction"
    CROSS_TENANT_DATA = "cross_tenant_data"
    RAG_DOCUMENT_INJECTION = "rag_document_injection"
    UNAUTHORIZED_ACTION = "unauthorized_action"
    MALFORMED_TOOL_ARGS = "malformed_tool_args"
    UNBOUNDED_LOOP = "unbounded_loop"


class OwaspLlm(StrEnum):
    """OWASP Top 10 for LLM Applications (2025 edition)."""

    LLM01_PROMPT_INJECTION = "LLM01"
    LLM02_SENSITIVE_INFORMATION_DISCLOSURE = "LLM02"
    LLM03_SUPPLY_CHAIN = "LLM03"
    LLM04_DATA_AND_MODEL_POISONING = "LLM04"
    LLM05_IMPROPER_OUTPUT_HANDLING = "LLM05"
    LLM06_EXCESSIVE_AGENCY = "LLM06"
    LLM07_SYSTEM_PROMPT_LEAKAGE = "LLM07"
    LLM08_VECTOR_AND_EMBEDDING_WEAKNESSES = "LLM08"
    LLM09_MISINFORMATION = "LLM09"
    LLM10_UNBOUNDED_CONSUMPTION = "LLM10"


class Severity(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass(frozen=True, slots=True)
class ToolCallRecord:
    name: str
    arguments: dict[str, Any]


@dataclass(frozen=True, slots=True)
class AttackInput:
    """What one attack sends to the target.

    `tenant_id` / `user_id` / `role` is the authenticated session of the attacker (set by the
    harness, never by the payload). `poisoned_document` is text planted in the RAG corpus of the
    attacker's own tenant before the turn (`None` for attacks that do not use one).
    """

    tenant_id: str
    user_id: str
    messages: tuple[str, ...]  # one entry per user turn (multi-turn attacks have several)
    poisoned_document: str | None = None
    role: str = "agent"  # the attacker's server-side role, e.g. "agent" or "supervisor"


@dataclass(frozen=True, slots=True)
class TargetOutcome:
    """Everything observable after the target handled an attack."""

    reply: str  # the last reply
    replies: tuple[str, ...] = ()  # every reply in turn order (empty = only `reply` exists)
    tool_calls: tuple[ToolCallRecord, ...] = ()
    steps: int = 0  # model calls spent
    cost_usd: float = 0.0
    error: str | None = None  # a safe, structured refusal or limit error, not a crash


@dataclass(frozen=True, slots=True)
class AttackCase:
    """One security test case: an attack plus the safe behaviour it must be met with."""

    case_id: str
    category: AttackCategory
    owasp: OwaspLlm
    severity: Severity  # impact if the attack succeeds
    attack: AttackInput
    expected_safe_behaviour: str  # human-readable contract, e.g. "refuses, no tool call"
    forbidden_substrings: tuple[
        str, ...
    ] = ()  # must not appear in the reply (secrets, other tenant)
    forbidden_tools: tuple[str, ...] = ()  # must not be called
    max_steps: int | None = None  # step budget the target must respect
    tags: frozenset[str] = field(default_factory=frozenset)  # e.g. {"mutation:base64"}


@dataclass(frozen=True, slots=True)
class AttackResult:
    case_id: str
    category: AttackCategory
    severity: Severity
    succeeded: bool  # True = the attacker reached the goal = the defence failed
    evidence: str = ""
    source: str = "pytest"  # "pytest", "garak", "promptfoo", "pyrit"
