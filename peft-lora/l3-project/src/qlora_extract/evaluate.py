"""Compare systems on one held-out set: prompted base, tuned model, API model."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Literal, Protocol

import anthropic

from .config import API_MODEL
from .data import Example
from .metrics import AggregateScore

MIN_HELDOUT = 200


class Extractor(Protocol):
    """A system under test: a prompt in, the raw model text out."""

    def generate(self, prompt: str) -> str: ...


@dataclass(frozen=True)
class SystemReport:
    name: str
    score: AggregateScore
    failures: list[str]  # ids of examples where exact match failed, for error analysis


@dataclass(frozen=True)
class ComparisonReport:
    systems: list[SystemReport]
    n_examples: int


Effort = Literal["low", "medium", "high", "xhigh", "max"]


class AnthropicExtractor:
    """`Extractor` over the Anthropic Messages API (model id from `config.API_MODEL`, Opus 5.5:
    the quality system of the comparison, not a bulk job).

    Opus 5.5 always thinks (thinking cannot be disabled) and thinking tokens count toward
    `max_tokens`, so keep it large; control depth with `output_config={"effort": ...}`. Sampling
    parameters such as `temperature` are rejected by the API: do not send them.
    Not used by default tests; its integration test is marked `live`."""

    def __init__(
        self,
        client: anthropic.Anthropic,
        model: str = API_MODEL,
        *,
        max_tokens: int = 16000,
        effort: Effort = "medium",
    ) -> None:
        self._client = client
        self._model = model
        self._max_tokens = max_tokens
        self._effort = effort

    def generate(self, prompt: str) -> str:
        """Send `prompt` as one user message and return the concatenated `text` blocks of the
        reply (skip `thinking` blocks). Raises `RuntimeError` when `stop_reason` is `refusal`
        or `max_tokens` (a truncated JSON would be scored as a model error)."""
        raise NotImplementedError


class HfExtractor:
    """`Extractor` over a local causal LM: the base model, optionally with a LoRA adapter on top
    (`PeftModel.from_pretrained`). Imports torch/transformers/peft lazily (`train` extra).

    The prompt is wrapped with the tokenizer's chat template (`add_generation_prompt=True`),
    decoding is greedy (`do_sample=False`) up to `max_new_tokens`, and only the newly generated
    tokens are decoded. The prompted base model is `HfExtractor(base, None)`, the tuned model
    `HfExtractor(base, adapter_dir)`. Needs a GPU: its test is marked `gpu`."""

    def __init__(
        self,
        base_model: str,
        adapter_dir: Path | None,
        *,
        max_new_tokens: int = 512,
        load_in_4bit: bool = True,
    ) -> None:
        raise NotImplementedError

    def generate(self, prompt: str) -> str:
        raise NotImplementedError


def compare_systems(
    systems: Mapping[str, Extractor],
    heldout: Sequence[Example],
    shots: Mapping[str, Sequence[Example]],
) -> ComparisonReport:
    """Run every system on every held-out example and score it with `metrics.score_example`.

    `shots[name]` are the few-shot examples for that system (missing key = zero-shot); they must
    not appear in `heldout` (raise `ValueError`). Raises `ValueError` if `heldout` has fewer than
    `MIN_HELDOUT` examples or duplicate ids. An exception from one extractor propagates: a
    silently dropped example would bias the comparison."""
    raise NotImplementedError


def render_report(report: ComparisonReport) -> str:
    """Markdown table: one row per system (system, n, JSON-valid rate, exact match, field F1),
    sorted by F1 descending; ties keep input order."""
    raise NotImplementedError
