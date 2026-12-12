"""Classify why cases failed."""

from __future__ import annotations

from collections import Counter

from rag_eval.models import EvalCase, FailureCause, RagAnswer, RunRecord


def classify_failure(case: EvalCase, answer: RagAnswer) -> FailureCause:
    """Decision order: refusal problem first (refused an answerable case, or answered a
    negative one) -> REFUSAL; no relevant source in the top 5 -> RETRIEVAL; a relevant source
    retrieved but its text lacks the expected answer -> CHUNKING; otherwise GENERATION."""
    raise NotImplementedError


def summarize_failures(
    record: RunRecord, cases: list[EvalCase], answers: dict[str, RagAnswer]
) -> Counter[FailureCause]:
    """Count causes over the FAILED cases only (ERROR cases are infrastructure, not causes).
    `answers` is keyed by case id and comes from the stored traces (`TraceSink.get` on each
    `CaseResult.trace_id`)."""
    raise NotImplementedError
