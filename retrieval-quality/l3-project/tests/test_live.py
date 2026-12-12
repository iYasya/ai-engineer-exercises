"""Live: real LLM rewriting and the local cross-encoder reranker; deselected by default."""

from __future__ import annotations

import pytest

TODO = "not written yet"


@pytest.mark.live
def test_live_standalone_rewrite_with_claude() -> None:
    """`AnthropicTextModel` from `retrieval_lab.llm` with a real key."""
    pytest.skip(TODO)


@pytest.mark.live
def test_live_cross_encoder_rerank_reports_ndcg_and_latency() -> None:
    """`CrossEncoderReranker` (needs the `rerank` extra and a model download) on the labelled set:
    report nDCG@10 and p95 latency for hybrid vs hybrid + rerank. Record the numbers; no
    improvement is asserted."""
    pytest.skip(TODO)
