"""The live reranker: a local cross-encoder (optional `rerank` extra, imported lazily)."""

from __future__ import annotations

from collections.abc import Sequence

from retrieval_lab.models import Chunk
from retrieval_lab.settings import RERANK_MODEL


class CrossEncoderReranker:
    """`Reranker` over a `sentence-transformers` `CrossEncoder`, e.g.
    `cross-encoder/ms-marco-MiniLM-L6-v2` (`settings.RERANK_MODEL`). Runs on CPU, costs no API
    tokens, and replaces the LLM-graded reranker (an LLM over 50 candidates x 100 queries costs
    several dollars per run)."""

    def __init__(self, model_name: str = RERANK_MODEL) -> None:
        """Import `sentence_transformers` here, not at module level, so the default install and
        tests work without the extra. A missing extra raises an `ImportError` that says
        `uv sync --extra rerank`."""
        raise NotImplementedError

    async def rerank(self, query: str, chunks: Sequence[Chunk]) -> list[float]:
        """One score per chunk, in input order (higher is better; raw cross-encoder logits are
        fine because only the order is used). Empty `chunks` returns `[]` without loading the
        model. Run the blocking `predict` call off the event loop (`asyncio.to_thread`)."""
        raise NotImplementedError
