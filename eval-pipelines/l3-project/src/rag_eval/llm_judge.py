"""A `Judge` backed by Anthropic. Used only by `live` tests and real runs."""

from __future__ import annotations

from rag_eval.config import judge_model
from rag_eval.models import EvalCase, RagAnswer
from rag_eval.ports import ModelClient


class LlmJudge:
    """Prompts a `ModelClient` (wrap it in `CachedModelClient`) and parses a 0..1 score.

    The default model is `config.judge_model()` (`claude-haiku-5-5`: scoring every case on every
    run is a bulk role). `version` must change when the judge model or its prompt changes."""

    def __init__(self, client: ModelClient, model: str | None = None) -> None:
        self.client = client
        self.model = model or judge_model()

    @property
    def version(self) -> str:
        raise NotImplementedError

    def faithfulness(self, case: EvalCase, answer: RagAnswer) -> float:
        """Raises `ValueError` when the model reply has no parsable score in [0, 1]."""
        raise NotImplementedError

    def answer_relevance(self, case: EvalCase, answer: RagAnswer) -> float:
        raise NotImplementedError


def anthropic_client() -> ModelClient:
    """Adapter from the `anthropic` SDK (`Anthropic().messages.create`) to `ModelClient`."""
    raise NotImplementedError
