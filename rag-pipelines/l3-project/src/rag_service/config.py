"""Settings from the environment (`RAG_` prefix) or `.env`."""

from __future__ import annotations

from pydantic_settings import BaseSettings, SettingsConfigDict

DEFAULT_JUDGE_MODEL = "claude-haiku-5-5"
"""LLM-as-judge runs once per eval question (a bulk role), so it defaults to Haiku 5.5."""


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="RAG_", env_file=".env", extra="ignore")

    database_url: str = "postgresql://rag:rag@localhost:5432/rag"
    model: str = "claude-opus-5-5"  # answer role: quality matters, so Opus 5.5
    judge_model: str = DEFAULT_JUDGE_MODEL
    embedding_dim: int = 384
    chunk_max_tokens: int = 300
    chunk_overlap_tokens: int = 40
    top_k: int = 20  # candidates fetched from the vector store
    rerank_top_n: int = 5  # chunks kept after reranking
    relevance_threshold: float = 0.35  # below this reranker score a chunk is irrelevant
    context_budget_tokens: int = 3000
    max_regenerations: int = 1  # retries after an answer with an invented citation
    # USD per million tokens, required (`RAG_PRICE_INPUT_PER_MTOK`, `RAG_PRICE_OUTPUT_PER_MTOK`):
    # take them from the provider's current price list for `model`.
    price_input_per_mtok: float
    price_output_per_mtok: float
