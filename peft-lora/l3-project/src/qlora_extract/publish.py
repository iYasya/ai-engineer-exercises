"""Adapter packaging: publish it apart from the base, and serve it as LoRA or merged."""

from __future__ import annotations

from pathlib import Path


def validate_adapter_dir(adapter_dir: Path) -> list[str]:
    """Return problems found (empty list = publishable). Checks: `adapter_config.json` exists and
    names a `base_model_name_or_path`; adapter weights exist; no base-model weight files are
    mixed in (reject by size or by the absence of the adapter's expected tensor names); a
    tokenizer is present. Never raises for a bad directory, only reports."""
    raise NotImplementedError


def publish_adapter(
    adapter_dir: Path, repo_id: str, *, base_revision: str, private: bool = True
) -> str:
    """Upload ONLY the adapter directory (config, adapter weights, tokenizer, model card) to its
    own Hub model repo via `huggingface_hub.HfApi` (import lazily; `train` extra) and return the
    commit hash. The card names the base model (`base_model_name_or_path` from
    `adapter_config.json`) and `base_revision` (`TrainConfig.base_model_revision`). Runs
    `validate_adapter_dir` first and raises `ValueError` listing the problems before any
    network call."""
    raise NotImplementedError


def adapter_size_ratio(adapter_dir: Path, base_model_bytes: int) -> float:
    """Adapter weight bytes divided by `base_model_bytes`. Raises `ValueError` if the base size
    is not positive."""
    raise NotImplementedError


def merge_adapter(base_model: str, adapter_dir: Path, out_dir: Path) -> Path:
    """Load the base in bf16 (not 4-bit), apply the adapter, `merge_and_unload()` and save to
    `out_dir`. Returns `out_dir`. Needs the `train` extra; marked `gpu` in tests."""
    raise NotImplementedError


def max_logit_diff(merged: list[list[float]], unmerged: list[list[float]]) -> float:
    """Largest absolute difference between two logit matrices (one row per prompt).
    Raises `ValueError` on shape mismatch. The tolerance you accept is a decision to justify."""
    raise NotImplementedError


def build_serve_command(
    base_model: str, adapter_dir: Path | None, merged_dir: Path | None
) -> list[str]:
    """Argv for an OpenAI-compatible inference server (`vllm serve`).

    Exactly one of `adapter_dir` (serve the base with `--enable-lora --lora-modules
    <name>=<adapter_dir>`) and `merged_dir` (serve the merged weights as the model) must be
    given, otherwise `ValueError`. Only builds the argv; never starts a process."""
    raise NotImplementedError
