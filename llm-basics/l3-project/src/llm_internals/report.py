"""The tokenization report: token counts, cost and context-window share per counter and text."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path

from llm_internals.token_counters import TokenCounter


@dataclass(frozen=True)
class Prices:
    as_of: str
    usd_per_million_input_tokens: Mapping[str, float]
    context_window_tokens: Mapping[str, int]


@dataclass(frozen=True)
class ReportRow:
    counter: str
    text_label: str  # e.g. "en", "uk"
    tokens: int
    tokens_per_word: float  # tokens / len(text.split())
    cost_usd: float  # for the single text, at the counter's input price
    context_share: float  # tokens / context window, 0..1


def load_prices(path: Path) -> Prices:
    """Parse `data/prices.toml`. Raises ValueError if `as_of` is still the TODO placeholder
    (the date makes the prices and context windows citable) or a price is negative or not a
    number. A price of 0.0 is allowed for a model you run yourself (the Qwen tokenizer)."""
    raise NotImplementedError


def build_report(
    counters: Sequence[TokenCounter], texts: Mapping[str, str], prices: Prices
) -> list[ReportRow]:
    """One row per (counter, text). Raises KeyError naming the counter when `prices` has no
    price or context window for it; raises ValueError for fewer than three counters or an
    empty text. Texts: the English paragraph and its Ukrainian translation (`load_paragraphs`)."""
    raise NotImplementedError


def render_markdown(rows: Sequence[ReportRow]) -> str:
    """A Markdown table, sorted by text label then tokens, ready to paste into the README.

    Columns exactly: `tokenizer | language | tokens | tokens_per_word | cost_usd | context_share`.
    """
    raise NotImplementedError


def load_paragraphs(data_dir: Path) -> dict[str, str]:
    """Read the Task 1 paragraph pair: `paragraph_en.txt` and `paragraph_uk.txt` in `data_dir`.

    Returns `{"en": ..., "uk": ...}`, the `texts` argument of `build_report`. Raises
    `FileNotFoundError` naming the missing file. You put your Task 1 texts there (not committed
    here: the paragraph is yours)."""
    raise NotImplementedError
