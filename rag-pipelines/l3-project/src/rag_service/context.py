"""Context assembly: dedupe, token budget, `<document id>` prompt, and the log of what went in."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass

from rag_service.models import ScoredChunk


@dataclass(frozen=True, slots=True)
class ContextResult:
    included: tuple[ScoredChunk, ...]
    dropped_duplicates: tuple[str, ...]  # chunk ids
    dropped_over_budget: tuple[str, ...]  # chunk ids
    tokens: int


def assemble_context(
    chunks: Sequence[ScoredChunk],
    *,
    budget_tokens: int,
    count_tokens: Callable[[str], int],
    duplicate_threshold: float = 0.9,
) -> ContextResult:
    """Walk `chunks` best first. Skip a chunk whose text is a near-duplicate (similarity >=
    `duplicate_threshold`, your measure: Jaccard on shingles, embeddings...) of one already
    kept; stop adding when the next chunk would exceed `budget_tokens` (decide: skip it or
    stop). Log chunk ids included and dropped (`logging`), and decide the final order
    (best first, or best at the edges because of "lost in the middle")."""
    raise NotImplementedError


def render_documents(chunks: Sequence[ScoredChunk]) -> str:
    """`<document id="{chunk_id}" source="{link}">text</document>` per chunk. Escape text so a
    chunk containing `</document>` cannot break out of its tag (prompt injection)."""
    raise NotImplementedError


SYSTEM_PROMPT_TODO = (
    "Write the grounded-answer system prompt: only from documents, cite ids, refuse."
)
