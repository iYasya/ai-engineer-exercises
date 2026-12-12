"""The assistant: sign-in -> permissions-aware retrieval -> answer."""

from __future__ import annotations

from dataclasses import dataclass

from anthropic import AsyncAnthropic, AsyncAnthropicBedrockMantle

from .config import ANSWER_EFFORT, ANSWER_MAX_TOKENS, ANSWER_MODEL, Effort
from .models import Chunk, UserContext
from .oidc import TokenValidator
from .retrieval import Retriever


@dataclass(frozen=True)
class Answer:
    text: str
    sources: list[Chunk]


async def authenticate(validator: TokenValidator, bearer_token: str) -> UserContext:
    """Validate the bearer access token and build a `UserContext` (principals still empty
    until group expansion). Raises `TokenRejectedError` for any invalid token."""
    raise NotImplementedError


class KnowledgeAssistant:
    """`client` is the private Bedrock client from `network.build_model_client` in deployment
    (then `model` is the Bedrock id, e.g. `anthropic.claude-opus-5-5`) or `AsyncAnthropic` in
    tests. Send `max_tokens=self.max_tokens` and `output_config={"effort": self.effort}`; no
    `temperature`, and thinking cannot be disabled on Claude Opus 5.5."""

    def __init__(
        self,
        retriever: Retriever,
        client: AsyncAnthropic | AsyncAnthropicBedrockMantle,
        model: str = ANSWER_MODEL,
        max_tokens: int = ANSWER_MAX_TOKENS,
        effort: Effort = ANSWER_EFFORT,
    ) -> None:
        self.retriever = retriever
        self.client = client
        self.model = model
        self.max_tokens = max_tokens  # thinking counts toward it on Opus 5.5
        self.effort = effort

    async def answer(self, user: UserContext, question: str) -> Answer:
        """Retrieve as `user`, then ask the model with only the retrieved chunks as context.
        Never puts a chunk the user cannot see into the prompt. If nothing is retrieved,
        answer that nothing was found without calling the model."""
        raise NotImplementedError
