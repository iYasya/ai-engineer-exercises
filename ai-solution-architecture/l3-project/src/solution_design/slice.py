"""Thin vertical slice: a claims-handler question -> policy retrieval -> model -> answer.

Every external service sits behind a Protocol, so the slice runs against fakes in tests and
against real cloud services when deployed. Pick the real stack from your ADRs.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol

from anthropic import (
    AsyncAnthropic,
    AsyncAnthropicBedrockMantle,
    AsyncAnthropicFoundry,
    AsyncAnthropicVertex,
)

from solution_design.config import ANSWER_MODEL, DEFAULT_EFFORT, DEFAULT_MAX_TOKENS, Effort

ModelClient = (
    AsyncAnthropic | AsyncAnthropicBedrockMantle | AsyncAnthropicFoundry | AsyncAnthropicVertex
)
"""First-party client or the platform client of your ADR (Bedrock Mantle, Foundry, Vertex AI);
all expose the same `messages.create`. Platform clients need the matching `anthropic[...]`
extra and a platform model id (e.g. `anthropic.claude-opus-5-5` on Bedrock)."""


@dataclass(frozen=True)
class PolicyPassage:
    policy_id: str
    text: str
    score: float


@dataclass(frozen=True)
class Answer:
    text: str
    citations: list[str] = field(default_factory=list)
    """Policy ids the answer relies on; never an id that was not retrieved."""
    input_tokens: int = 0
    output_tokens: int = 0
    refused: bool = False


class PolicyRetriever(Protocol):
    async def search(self, query: str, policy_ids: list[str], top_k: int) -> list[PolicyPassage]:
        """Passages from the given policies only (access control by policy id), best first."""
        ...


class ClaimsSystem(Protocol):
    async def case_history(self, claim_id: str) -> str:
        """Read-only case summary. Raises `KeyError` for an unknown claim."""
        ...


class LlmClient(Protocol):
    async def generate(self, system: str, prompt: str) -> tuple[str, int, int]:
        """Return (text, input_tokens, output_tokens). The Anthropic adapter lives behind this."""
        ...


class AnthropicLlm:
    """Real `LlmClient` over the Anthropic API or the cloud-platform client of your ADR (see
    `ModelClient`). Used by the `live` test and the deployed slice.

    Sends `max_tokens` and `output_config={"effort": effort}`; no `temperature` (rejected on
    Claude Opus 5.5) and no attempt to disable thinking (always on for this model; thinking
    tokens count toward `max_tokens`). Pick `effort` against the latency NFR. The default model
    is Opus 5.5 (`config.ANSWER_MODEL`); the load test and the synthetic-data generators pass
    `config.LOAD_TEST_MODEL` / `config.SYNTHETIC_MODEL` (Haiku 5.5, bulk roles)."""

    def __init__(
        self,
        client: ModelClient,
        model: str = ANSWER_MODEL,
        max_tokens: int = DEFAULT_MAX_TOKENS,
        effort: Effort = DEFAULT_EFFORT,
    ) -> None:
        self.client = client
        self.model = model
        self.max_tokens = max_tokens
        self.effort = effort

    async def generate(self, system: str, prompt: str) -> tuple[str, int, int]:
        """One `messages.create` call. Returns the concatenated text blocks and
        `usage.input_tokens` / `usage.output_tokens`. A `refusal` stop reason raises
        `RuntimeError`; SDK errors propagate (the SDK already retries)."""
        raise NotImplementedError


class ClaimsAssistant:
    def __init__(
        self,
        retriever: PolicyRetriever,
        claims: ClaimsSystem,
        llm: LlmClient,
        top_k: int = 4,
        min_score: float = 0.3,
    ) -> None:
        self.retriever = retriever
        self.claims = claims
        self.llm = llm
        self.top_k = top_k
        self.min_score = min_score

    async def answer(self, question: str, claim_id: str, policy_ids: list[str]) -> Answer:
        """Answer a handler's question about one claim.

        Steps: fetch the case history, retrieve passages (>= `min_score`) from `policy_ids`,
        build a prompt, call the model, return an `Answer` with citations and token usage.
        With no passage above `min_score` return `refused=True` without calling the model.
        An unknown `claim_id` propagates `KeyError`. Read-only: no write actions in this slice.
        """
        raise NotImplementedError
