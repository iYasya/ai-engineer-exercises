"""Deterministic test infrastructure (already working): no network, no LLM."""

from __future__ import annotations

from collections.abc import Mapping

from rag_eval.models import EvalCase, RagAnswer
from rag_eval.ports import ModelRequest, ModelResponse


class ScriptedRag:
    """Answers by question lookup; raises the stored exception to simulate infra errors."""

    def __init__(self, answers: Mapping[str, RagAnswer | Exception]) -> None:
        self.answers = dict(answers)
        self.calls: list[str] = []

    def answer(self, question: str) -> RagAnswer:
        self.calls.append(question)
        result = self.answers[question]
        if isinstance(result, Exception):
            raise result
        return result


class FakeJudge:
    """Fixed scores per case id (default 1.0), so gate and diff tests control the numbers."""

    def __init__(
        self,
        faithfulness: Mapping[str, float] | None = None,
        relevance: Mapping[str, float] | None = None,
        version: str = "fake-judge-1",
    ) -> None:
        self._faith = dict(faithfulness or {})
        self._rel = dict(relevance or {})
        self.version = version
        self.calls = 0

    def faithfulness(self, case: EvalCase, answer: RagAnswer) -> float:
        self.calls += 1
        return self._faith.get(case.id, 1.0)

    def answer_relevance(self, case: EvalCase, answer: RagAnswer) -> float:
        self.calls += 1
        return self._rel.get(case.id, 1.0)


class CountingModelClient:
    """Returns `echo:<prompt>` and counts calls: a cache hit must not increase `calls`."""

    def __init__(self) -> None:
        self.calls = 0

    def complete(self, request: ModelRequest) -> ModelResponse:
        self.calls += 1
        return ModelResponse(text=f"echo:{request.prompt}", input_tokens=10, output_tokens=5)


class InMemoryTraceSink:
    def __init__(self) -> None:
        self.traces: dict[str, tuple[str, EvalCase, RagAnswer]] = {}

    def record(self, run_id: str, case: EvalCase, answer: RagAnswer) -> str:
        trace_id = f"{run_id}:{case.id}"
        self.traces[trace_id] = (run_id, case, answer)
        return trace_id

    def get(self, trace_id: str) -> RagAnswer:
        return self.traces[trace_id][2]
