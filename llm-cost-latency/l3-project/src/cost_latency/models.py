"""Shared data types and the interface of the wrapped feature."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Protocol

from pydantic import BaseModel

DEFAULT_SMALL_MODEL = "claude-haiku-5-5"
DEFAULT_LARGE_MODEL = "claude-opus-5-5"


class TokenUsage(BaseModel):
    """Token counts of one model call, as reported by the API."""

    input_tokens: int = 0
    output_tokens: int = 0
    cache_creation_input_tokens: int = 0
    cache_read_input_tokens: int = 0


class ExtractionRequest(BaseModel):
    """One call of the wrapped feature."""

    user_id: str
    feature: str = "document_extractor"
    instructions: str  # static part: identical for every document, so it is cacheable
    document: str  # dynamic part


class ExtractionResult(BaseModel):
    """What the feature returns, plus accounting."""

    data: dict[str, Any]
    model: str
    usage: TokenUsage
    latency_s: float
    from_cache: bool = False


class ValidationFailed(Exception):
    """The model output did not satisfy the schema or the business checks.

    The call still happened and was billed, so the exception carries its accounting: the router
    needs `model`, `usage` and `latency_s` to record the wasted small-model call.
    """

    def __init__(self, message: str, *, model: str, usage: TokenUsage, latency_s: float) -> None:
        super().__init__(message)
        self.model = model
        self.usage = usage
        self.latency_s = latency_s


class ExtractionFeature(Protocol):
    """The existing LLM feature being optimised. Has no knowledge of routing or caching.

    `extract` calls `model`, validates the output and raises `ValidationFailed` (carrying the
    failed call's usage and latency) if it is invalid.
    """

    async def extract(self, request: ExtractionRequest, *, model: str) -> ExtractionResult: ...


@dataclass(frozen=True)
class ModelConfig:
    """Model ids are configuration, not constants in the code."""

    small: str = DEFAULT_SMALL_MODEL
    large: str = DEFAULT_LARGE_MODEL
