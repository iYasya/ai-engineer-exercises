"""Live: real LLM rewriting and a real reranker; deselected by default."""

from __future__ import annotations

import pytest

TODO = "not written yet"


@pytest.mark.live
def test_live_standalone_rewrite_with_claude() -> None:
    """`AnthropicTextModel` from `retrieval_lab.llm` with a real key."""
    pytest.skip(TODO)


@pytest.mark.live
def test_live_rerank_improves_ndcg_over_hybrid() -> None:
    """`LlmReranker` (or your hosted rerank adapter) on the labelled set."""
    pytest.skip(TODO)
