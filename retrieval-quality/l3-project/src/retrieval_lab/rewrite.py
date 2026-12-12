"""LLM query rewriting. Each mode is switched on and evaluated on its own."""

from __future__ import annotations

from collections.abc import Sequence

from retrieval_lab.ports import TextModel


async def standalone_query(model: TextModel, query: str, history: Sequence[str]) -> str:
    """Rewrite a follow-up ("and how much is it?") into a self-contained query using `history`.

    With empty history return `query` unchanged without calling the model.
    If the model returns an empty string, fall back to the original query.
    """
    raise NotImplementedError


async def multi_query(model: TextModel, query: str, n: int = 3) -> list[str]:
    """Ask the model for `n` differently worded variants of `query`.

    The original query is always first in the result, duplicates (case-insensitive) are dropped,
    and unparsable model output degrades to `[query]` rather than raising.
    """
    raise NotImplementedError
