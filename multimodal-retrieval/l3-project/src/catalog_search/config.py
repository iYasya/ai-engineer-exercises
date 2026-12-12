"""Model ids and runtime settings live here (and in the environment), never inline in calls."""

from __future__ import annotations

import os
from dataclasses import dataclass

DEFAULT_CAPTION_MODEL = "claude-haiku-5-5"
"""Captioning ~10k images is a bulk job: `claude-haiku-5-5` through the Message Batches API
(about $2) instead of the repo default `claude-opus-5-5` (about $40-70)."""

DEFAULT_EMBEDDING_MODEL = "ViT-B-16-SigLIP2"
DEFAULT_EMBEDDING_PRETRAINED = "webli"
"""A multilingual SigLIP 2 model through open_clip, so Ukrainian queries work. The pair is listed
by `open_clip.list_pretrained()` (weights from `timm/ViT-B-16-SigLIP2` on the HF Hub)."""


@dataclass(frozen=True)
class Settings:
    caption_model: str = DEFAULT_CAPTION_MODEL
    embedding_model: str = DEFAULT_EMBEDDING_MODEL
    embedding_pretrained: str = DEFAULT_EMBEDDING_PRETRAINED
    dsn: str | None = None
    """PostgreSQL DSN for the pgvector store (`integration` tests)."""

    @classmethod
    def from_env(cls) -> Settings:
        """Reads `CATALOG_SEARCH_CAPTION_MODEL`, `CATALOG_SEARCH_EMBEDDING_MODEL`,
        `CATALOG_SEARCH_EMBEDDING_PRETRAINED` and `CATALOG_SEARCH_DSN`; unset keeps the default."""
        return cls(
            caption_model=os.environ.get("CATALOG_SEARCH_CAPTION_MODEL", DEFAULT_CAPTION_MODEL),
            embedding_model=os.environ.get(
                "CATALOG_SEARCH_EMBEDDING_MODEL", DEFAULT_EMBEDDING_MODEL
            ),
            embedding_pretrained=os.environ.get(
                "CATALOG_SEARCH_EMBEDDING_PRETRAINED", DEFAULT_EMBEDDING_PRETRAINED
            ),
            dsn=os.environ.get("CATALOG_SEARCH_DSN"),
        )
