"""Fixtures: two real-shaped model configs (MHA and GQA) written as `config.json` files.
No GPU spec fixture: GPU numbers are inputs the learner takes from a datasheet."""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

import pytest

MHA_CONFIG = {  # Llama-2-7B shape
    "hidden_size": 4096,
    "num_hidden_layers": 32,
    "num_attention_heads": 32,
    "num_key_value_heads": 32,
    "max_position_embeddings": 4096,
    "intermediate_size": 11008,
    "vocab_size": 32000,
}
GQA_CONFIG = {  # Llama-3-8B shape
    "hidden_size": 4096,
    "num_hidden_layers": 32,
    "num_attention_heads": 32,
    "num_key_value_heads": 8,
    "max_position_embeddings": 8192,
    "intermediate_size": 14336,
    "vocab_size": 128256,
}


@pytest.fixture
def write_config(tmp_path: Path) -> Callable[[dict[str, int], str], Path]:
    def _write(config: dict[str, int], name: str = "config.json") -> Path:
        path = tmp_path / name
        path.write_text(json.dumps(config))
        return path

    return _write


@pytest.fixture
def mha_config_path(write_config: Callable[[dict[str, int], str], Path]) -> Path:
    return write_config(MHA_CONFIG, "mha.json")


@pytest.fixture
def gqa_config_path(write_config: Callable[[dict[str, int], str], Path]) -> Path:
    return write_config(GQA_CONFIG, "gqa.json")
