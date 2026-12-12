"""Data model shared by every module. Change it if your design needs it."""

from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, Field


class EvalCase(BaseModel):
    """One dataset row. A negative case has `answerable=False`, no `relevant_sources`, and the
    correct behaviour is to refuse."""

    id: str
    question: str
    expected_answer: str | None = None
    relevant_sources: list[str] = Field(default_factory=list)
    answerable: bool = True
    tags: list[str] = Field(default_factory=list)


class Dataset(BaseModel):
    version: str  # content hash, see `dataset.dataset_version`
    cases: list[EvalCase]


class RetrievedChunk(BaseModel):
    source: str
    text: str
    score: float | None = None


class RagAnswer(BaseModel):
    """What a pipeline returns for one question, with everything the scorers and the trace need."""

    answer: str
    refused: bool
    retrieved: list[RetrievedChunk]  # ranked, best first
    input_tokens: int = 0
    output_tokens: int = 0
    cost_usd: float = 0.0
    latency_s: float = 0.0


class CaseScores(BaseModel):
    """Scores of one case. `None` means "not applicable" (for example faithfulness of a refusal),
    never "failed"; applicability rules belong in `scorers.score_case`."""

    recall_at_5: float | None = None
    context_precision: float | None = None
    faithfulness: float | None = None
    answer_relevance: float | None = None
    correct_refusal: bool | None = None  # only for negative cases
    cost_usd: float = 0.0
    latency_s: float = 0.0


class RunVersions(BaseModel):
    """Everything needed to explain why two runs differ."""

    git_sha: str
    dataset: str
    prompt: str
    model: str
    judge: str
    pipeline: str  # for example "dense" or "hybrid"


class CaseStatus(StrEnum):
    PASSED = "passed"
    FAILED = "failed"
    ERROR = "error"  # infrastructure error (timeout, 5xx): not a failed case, excluded from metrics


class CaseResult(BaseModel):
    case_id: str
    status: CaseStatus
    scores: CaseScores | None = None  # None when status is ERROR
    error: str | None = None
    trace_id: str | None = None


class RunRecord(BaseModel):
    """What `store.save_run` writes as JSON: the stored unit of comparison."""

    run_id: str
    versions: RunVersions
    started_at: str  # ISO 8601 UTC
    results: list[CaseResult]
    aggregates: dict[str, float] = Field(default_factory=dict)


class FailureCause(StrEnum):
    RETRIEVAL = "retrieval"  # relevant source not in the top-k
    CHUNKING = "chunking"  # source retrieved but the chunk lacks the answer
    GENERATION = "generation"  # context was fine, the answer is wrong or unfaithful
    REFUSAL = "refusal"  # refused an answerable question, or answered a negative one
