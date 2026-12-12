"""Model ids and defaults live here (or in env), never inline in calls."""

from __future__ import annotations

import os

# Query rewriting runs once per conversational query, so it is a bulk role: Haiku 5.5.
# The answer-quality model is not used by this project. Override with RETRIEVAL_REWRITE_MODEL.
REWRITE_MODEL = os.environ.get("RETRIEVAL_REWRITE_MODEL", "claude-haiku-5-5")

# Local cross-encoder for the live reranker (no API cost). Override with RETRIEVAL_RERANK_MODEL.
RERANK_MODEL = os.environ.get("RETRIEVAL_RERANK_MODEL", "cross-encoder/ms-marco-MiniLM-L6-v2")

# CI gate: allowed absolute nDCG@10 drop against the committed baseline.
DEFAULT_MAX_DROP = 0.02
