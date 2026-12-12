"""Dataset filters. Each filter is a `FilterStep`; `report.run_filters` chains them and counts."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass

from sft_pipeline.models import Dialogue


@dataclass(frozen=True)
class FilterStep:
    """A named filter: `apply` returns the kept dialogues in the original order. It must be
    pure and must never mutate its input. `name` is what the report prints."""

    name: str
    apply: Callable[[Sequence[Dialogue]], list[Dialogue]]


def ngrams(text: str, n: int = 13) -> set[tuple[str, ...]]:
    """Word n-grams of `text` after lower-casing and whitespace/punctuation normalisation.
    A text shorter than `n` words yields an empty set (never a partial gram)."""
    raise NotImplementedError


def dialogue_text(dialogue: Dialogue) -> str:
    """All message contents joined by newlines, in order (the unit for dedup and 13-grams)."""
    raise NotImplementedError


def exact_dedup() -> FilterStep:
    """Drop dialogues whose normalised text equals an earlier one; keep the first occurrence."""
    raise NotImplementedError


def near_dedup(threshold: float = 0.85, num_perm: int = 128) -> FilterStep:
    """Drop near duplicates with `datasketch.MinHash` + `MinHashLSH` over word shingles.
    Keep the first of each cluster. Deterministic: fixed seed, no dependence on set order."""
    raise NotImplementedError


def length_filter(
    count_tokens: Callable[[str], int], *, min_tokens: int, max_tokens: int
) -> FilterStep:
    """Keep dialogues whose total token count is within `[min_tokens, max_tokens]` inclusive.
    `count_tokens` is injected, so the default run needs no real tokenizer."""
    raise NotImplementedError


def pii_filter(patterns: Sequence[str]) -> FilterStep:
    """Drop dialogues where any regex in `patterns` matches any message (emails, phone numbers,
    card numbers...). The learner chooses the patterns; an invalid regex raises `re.error` early."""
    raise NotImplementedError


def quality_filter(*, forbidden_phrases: Sequence[str], min_answer_chars: int) -> FilterStep:
    """Drop dialogues with an assistant answer shorter than `min_answer_chars`, one that looks
    truncated (no terminal punctuation) or one containing a forbidden phrase (off-style)."""
    raise NotImplementedError


def decontaminate(eval_dialogues: Sequence[Dialogue], n: int = 13) -> FilterStep:
    """Drop train dialogues that share at least one word `n`-gram with any eval dialogue."""
    raise NotImplementedError
