"""Stage 1: on-policy pair collection."""

from __future__ import annotations

from collections.abc import Sequence

from preference_tuning.clients import ReplyGenerator, ReplyScorer
from preference_tuning.models import Message, PreferencePair, PromptSamples


def sample_and_score(
    prompts: Sequence[tuple[str, list[Message]]],
    generator: ReplyGenerator,
    scorer: ReplyScorer,
    *,
    n_replies: int = 4,
    seed: int = 0,
) -> list[PromptSamples]:
    """Sample `n_replies` replies per `(prompt_id, prompt)` and score each. The project samples
    4 replies for each of 300+ held-out prompts of the fine-tuning-data dataset and scores them
    with the judge from the llm-as-judge skill (wrapped as a `ReplyScorer`).

    The seed passed to the generator must differ per prompt but be reproducible (derive it from
    `seed` and the prompt id). Order follows the input. Raises `ValueError` if the generator
    returns a different number of replies than requested.
    """
    raise NotImplementedError


def build_pairs(
    samples: Sequence[PromptSamples], *, min_margin: float = 0.0
) -> tuple[list[PreferencePair], int]:
    """Turn samples into best / worst pairs. Returns `(pairs, num_dropped_ties)`.

    `chosen` is the highest-scored reply, `rejected` the lowest. A prompt is dropped (and counted
    as a tie) when `best - worst <= min_margin`, or when the best and worst texts are identical.
    Prompts with fewer than 2 replies are skipped without counting. Ties between several best
    replies resolve to the first in input order. Output order follows the input.
    """
    raise NotImplementedError


def validate_pair(pair: PreferencePair) -> None:
    """Raise `ValueError` unless the pair is a valid TRL conversational record.

    Rules: the prompt is non-empty, alternates user/assistant after an optional system message and
    ends with a user message; `chosen` and `rejected` each hold exactly one non-empty assistant
    message; they differ; `chosen_score > rejected_score`. The error names the failing rule.
    """
    raise NotImplementedError


def to_trl_record(pair: PreferencePair) -> dict[str, list[dict[str, str]]]:
    """The `{"prompt": [...], "chosen": [...], "rejected": [...]}` dict that `DPOTrainer` reads
    (only those three keys, messages as `{"role", "content"}` dicts)."""
    raise NotImplementedError
