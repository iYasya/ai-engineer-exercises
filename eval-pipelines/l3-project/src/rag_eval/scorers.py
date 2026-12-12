"""Per-case scoring: combine metrics, judge scores and the refusal check."""

from __future__ import annotations

from rag_eval.models import CaseScores, EvalCase, RagAnswer
from rag_eval.ports import Judge


def score_case(case: EvalCase, answer: RagAnswer, judge: Judge) -> CaseScores:
    """Applicability rules:
    - answerable: recall_at_5 and context_precision from the retrieved sources, faithfulness and
      answer_relevance from the judge; `correct_refusal` stays None; a refusal scores 0 on
      relevance and the case is a refusal error (see `case_passed`).
    - negative: only `correct_refusal` (= `answer.refused`); retrieval and judge scores are None
      and the judge is not called.
    Cost and latency are copied from the answer in both cases."""
    raise NotImplementedError


def case_passed(case: EvalCase, scores: CaseScores, *, threshold: float = 0.5) -> bool:
    """Negative case: passed iff `correct_refusal`. Answerable: passed iff recall_at_5 > 0 and
    faithfulness and answer_relevance are both >= `threshold`."""
    raise NotImplementedError
