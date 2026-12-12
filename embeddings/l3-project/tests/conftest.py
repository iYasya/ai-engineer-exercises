"""Fixtures: a small seeded corpus and `FakeEmbedder`. No network, no real models."""

from __future__ import annotations

from pathlib import Path

import pytest

from semantic_search.embedders import FakeEmbedder
from semantic_search.models import Document, LabelledQuery


@pytest.fixture
def documents() -> list[Document]:
    return [
        Document(id="d1", text="how to reset a forgotten password"),
        Document(id="d2", text="invoice INV-2041 payment terms and due dates"),
        Document(id="d3", text="steps to cancel your subscription and get a refund"),
        Document(id="d4", text="troubleshooting slow network connection"),
        Document(id="d5", text="error code E-4417 means the device overheated"),
    ]


@pytest.fixture
def labelled_queries() -> list[LabelledQuery]:
    return [
        LabelledQuery("I forgot my login credentials", frozenset({"d1"})),
        LabelledQuery("E-4417", frozenset({"d5"})),
        LabelledQuery("stop paying and get money back", frozenset({"d3"})),
    ]


@pytest.fixture
def embedder() -> FakeEmbedder:
    return FakeEmbedder()


@pytest.fixture
def index_dir(tmp_path: Path) -> Path:
    return tmp_path / "index"
