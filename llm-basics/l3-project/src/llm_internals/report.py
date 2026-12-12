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
    tokens_per_char: float
    cost_usd: float  # for the single text, at the counter's input price
    context_share: float  # tokens / context window, 0..1


def load_prices(path: Path) -> Prices:
    """Parse `data/prices.toml`. Raises ValueError if `as_of` is still the TODO placeholder
    or a price is not a positive number."""
    raise NotImplementedError


def build_report(
    counters: Sequence[TokenCounter], texts: Mapping[str, str], prices: Prices
) -> list[ReportRow]:
    """One row per (counter, text). Raises KeyError naming the counter when `prices` has no
    price or context window for it; raises ValueError for fewer than three counters or an
    empty text."""
    raise NotImplementedError


def render_markdown(rows: Sequence[ReportRow]) -> str:
    """A Markdown table, sorted by text label then tokens, ready to paste into the README."""
    raise NotImplementedError
