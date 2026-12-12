"""The judge's model access. The judge depends on the `JudgeClient` protocol only."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any, Protocol

from calibrated_judge.config import JUDGE_EFFORT, JUDGE_MAX_TOKENS, judge_model


@dataclass(frozen=True, slots=True)
class JudgeCompletion:
    text: str
    model: str  # the exact model id the provider reports, stored with each grade
    input_tokens: int
    output_tokens: int
    latency_ms: float


class JudgeClient(Protocol):
    def complete(
        self, *, system: str, user: str, model: str, output_schema: Mapping[str, Any]
    ) -> JudgeCompletion:
        """One judge call whose reply must follow the JSON Schema `output_schema`
        (`Verdict.model_json_schema(by_alias=True)` or the `PairVerdict` one). Returns the reply
        text; the caller still validates it. Raises on transport errors; no partial text."""
        ...


class AnthropicJudgeClient:
    """Real client over `anthropic.Anthropic().messages.create` with structured output
    (`output_config={"format": {"type": "json_schema", "schema": ...}, "effort": ...}`). Used
    only by `live` tests and the CLI; the SDK is constructed lazily so importing the package
    needs no API key.

    Send `anthropic.transform_schema(output_schema)`, not the raw pydantic schema: structured
    outputs require `additionalProperties: false` on every object and reject `minLength`
    (which `Verdict.critique` has), so the raw schema gets a 400; the caller's validation still
    enforces the dropped constraints. Return the text block(s) only (skip thinking blocks), and
    raise when `stop_reason` is `"refusal"` or `"max_tokens"`: the text may not match the schema.

    The default model is `config.judge_model()` (`claude-haiku-5-5`: the judge is a bulk role).
    Do not send `temperature`: Haiku 5.5 and Opus 5.5 reject non-default sampling parameters with
    a 400. Thinking is adaptive and counts toward `max_tokens`, so keep the limit generous and
    set the depth with `effort` (see `config.py`)."""

    def __init__(
        self,
        default_model: str | None = None,
        max_tokens: int = JUDGE_MAX_TOKENS,
        effort: str = JUDGE_EFFORT,
    ) -> None:
        self.default_model = default_model or judge_model()
        self.max_tokens = max_tokens
        self.effort = effort

    def complete(
        self, *, system: str, user: str, model: str, output_schema: Mapping[str, Any]
    ) -> JudgeCompletion:
        raise NotImplementedError
