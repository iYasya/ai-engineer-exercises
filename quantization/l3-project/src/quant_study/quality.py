"""Domain-eval accuracy and perplexity, overall and per segment."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from quant_study.backend import ServingBackend
from quant_study.models import EvalExample, QualityRow, StudyPlan

MIN_EXAMPLES = 200


def load_examples(path: Path) -> list[EvalExample]:
    """Read JSONL (`id`, `segment`, `prompt`, `reference`). Raises `ValueError` on a bad line
    (with its number), a duplicate id, or fewer than `MIN_EXAMPLES` examples."""
    raise NotImplementedError


def is_correct(answer: str, reference: str) -> bool:
    """Task-specific match (for example normalized exact match). Your choice, but it must be
    deterministic and documented; two calls with the same arguments give the same result."""
    raise NotImplementedError


def perplexity(token_logprobs: Sequence[float]) -> float:
    """exp(-mean(logprob)). Raises `ValueError` on an empty sequence."""
    raise NotImplementedError


def evaluate(
    variant: str,
    examples: Sequence[EvalExample],
    backend: ServingBackend,
    *,
    context_len: int,
    stride: int,
) -> QualityRow:
    """Run the started `backend` over the examples: overall and per-segment accuracy, and
    sliding-window perplexity over the references (same `context_len` and `stride` for every
    variant). Segments are listed in sorted order; a segment with no examples is not invented."""
    raise NotImplementedError


def evaluate_all(
    plan: StudyPlan, backend: ServingBackend, examples: Sequence[EvalExample]
) -> list[QualityRow]:
    """Start each variant with `plan.vllm`, `evaluate` it with `plan.ppl_context_len` and
    `plan.ppl_stride`, stop it (even when evaluation fails); rows in plan order."""
    raise NotImplementedError
