"""Fixtures: a seeded docs folder copy, the fake embedder and the in-memory store.
PDF fixtures are not shipped: generate a small one in your tests (or add your own file)."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from doc_ingest.chunking import ChunkingConfig, WhitespaceTokenCounter
from doc_ingest.embeddings import HashEmbedder
from doc_ingest.store import InMemoryStore

FIXTURES = Path(__file__).parent / "fixtures" / "docs"


@pytest.fixture
def docs_dir(tmp_path: Path) -> Path:
    """A writable copy of `tests/fixtures/docs`, safe to edit and delete files in."""
    target = tmp_path / "docs"
    shutil.copytree(FIXTURES, target)
    return target


@pytest.fixture
def embedder() -> HashEmbedder:
    return HashEmbedder()


@pytest.fixture
def store() -> InMemoryStore:
    return InMemoryStore()


@pytest.fixture
def counter() -> WhitespaceTokenCounter:
    return WhitespaceTokenCounter()


@pytest.fixture
def config() -> ChunkingConfig:
    return ChunkingConfig(max_tokens=40, overlap_ratio=0.15)
