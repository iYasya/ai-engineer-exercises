"""Dataset loading, tokenization, length filtering and the length histogram."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path
from typing import Protocol

from ticket_classifier.config import TrainConfig


class TokenizerLike(Protocol):
    """The part of a Hugging Face tokenizer this project needs (so tests can fake it).

    Real `AutoTokenizer` instances satisfy this when called with `truncation=False`.
    """

    def __call__(self, text: Sequence[str], *, truncation: bool) -> dict[str, list[list[int]]]: ...


def load_tickets(config: TrainConfig) -> dict[str, list[dict[str, str]]]:
    """Load the dataset at `config.dataset_id` / `config.dataset_revision` as split name
    (`train`, `validation`, `test`) -> rows with `text` and `label`.

    Always passes the pinned revision. Raises `ValueError` when a split is missing or a label is
    not in `config.labels`. Import `datasets` lazily inside the function.
    """
    raise NotImplementedError


def tokenize_batch(
    batch: dict[str, list[str]], tokenizer: TokenizerLike, labels: Sequence[str]
) -> dict[str, list[list[int]] | list[int]]:
    """Function for `Dataset.map(batched=True, num_proc=...)`: returns `input_ids`,
    `attention_mask` and integer `labels` (index into `labels`) for a batch of texts.

    No padding here: padding is done per batch by a collator. Unknown label -> `ValueError`.
    """
    raise NotImplementedError


def keep_short_enough(example: dict[str, list[int]], max_length: int) -> bool:
    """Filter predicate: True when the tokenized example has at most `max_length` tokens."""
    raise NotImplementedError


def token_length_histogram(lengths: Sequence[int], bins: int, output: Path) -> Path:
    """Write a histogram of token lengths to `output` (PNG, matplotlib with the non-interactive
    `Agg` backend) and return the path.

    `bins` must be positive and `lengths` non-empty, else `ValueError`.
    """
    raise NotImplementedError
