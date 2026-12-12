"""Boundaries to everything external. Real implementations are `live`/integration only;
`fakes.py` has deterministic ones."""

from __future__ import annotations

from typing import Protocol

from pydantic import BaseModel

from rag_eval.config import JUDGE_EFFORT, JUDGE_MAX_TOKENS
from rag_eval.models import EvalCase, RagAnswer


class RagPipeline(Protocol):
    """The system under test. Build its generation step on a `ModelClient` wrapped in
    `CachedModelClient`, so a rerun of an unchanged case makes no model call."""

    def answer(self, question: str) -> RagAnswer: ...


class ModelRequest(BaseModel):
    """No sampling parameters: Haiku 5.5 and Opus 5.5 reject non-default `temperature`/`top_p`/
    `top_k` with a 400, so determinism comes from the cache, not from temperature 0. Thinking is
    adaptive (always on for Opus 5.5) and counts toward `max_tokens`, so keep it generous;
    `effort` sets the depth. Defaults come from `config.py`."""

    model: str
    system: str = ""
    prompt: str
    max_tokens: int = JUDGE_MAX_TOKENS
    effort: str = JUDGE_EFFORT  # output_config.effort: low | medium | high | xhigh | max


class ModelResponse(BaseModel):
    text: str
    input_tokens: int
    output_tokens: int


class ModelClient(Protocol):
    """One LLM call. The response cache wraps this."""

    def complete(self, request: ModelRequest) -> ModelResponse: ...


class Judge(Protocol):
    """LLM-as-judge scorers. Each returns a score in [0, 1]."""

    @property
    def version(self) -> str: ...

    def faithfulness(self, case: EvalCase, answer: RagAnswer) -> float:
        """Share of the answer's claims supported by the retrieved context."""
        ...

    def answer_relevance(self, case: EvalCase, answer: RagAnswer) -> float:
        """How well the answer addresses the question."""
        ...


class TraceSink(Protocol):
    """Stores one trace per case (Langfuse or similar) so a failed case opens its retrieval and
    generation."""

    def record(self, run_id: str, case: EvalCase, answer: RagAnswer) -> str:
        """Return the trace id."""
        ...

    def get(self, trace_id: str) -> RagAnswer:
        """The stored answer (retrieved chunks included) of a trace, so error analysis of a
        stored run reads its answers back. Raises `KeyError` for an unknown trace id."""
        ...
