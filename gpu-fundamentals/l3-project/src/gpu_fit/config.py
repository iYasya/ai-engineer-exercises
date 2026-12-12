"""Reading a Hugging Face `config.json`."""

from __future__ import annotations

from pathlib import Path

from gpu_fit.models import ModelConfig


def load_model_config(path: Path, *, num_params: int | None = None) -> ModelConfig:
    """Parse `config.json` into a `ModelConfig`.

    `num_params` is not in `config.json`; pass it explicitly or estimate it from the architecture
    (decide which and document the error; the fixture configs carry `hidden_size`,
    `intermediate_size` and `vocab_size` for an estimate). `num_key_value_heads` falls back to
    `num_attention_heads` when absent (MHA); `head_dim` falls back to
    `hidden_size // num_attention_heads`.

    Raises `FileNotFoundError` for a missing file and `ValueError` for a missing or non-positive
    required field, or a head count that does not divide evenly.
    """
    raise NotImplementedError
