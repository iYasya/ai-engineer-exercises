"""Forecast vs measurement. Needs the `measure` extra and a CUDA GPU; torch is imported lazily."""

from __future__ import annotations

from gpu_fit.models import Comparison, MeasuredRun, ModelConfig


def measure_peak_memory(
    model_id: str, *, context_length: int, concurrency: int, new_tokens: int = 32
) -> MeasuredRun:
    """Load `model_id` in bf16 on the GPU, generate with `concurrency` sequences of
    `context_length` tokens, and return `torch.cuda.max_memory_allocated()`.

    Call `torch.cuda.reset_peak_memory_stats()` before the run. Import torch and transformers
    inside this function. Raises `RuntimeError` when CUDA is not available.
    """
    raise NotImplementedError


def model_config_of(model_id: str) -> ModelConfig:
    """`ModelConfig` of a downloaded Hugging Face model (network or local cache; GPU tests only)."""
    raise NotImplementedError


def compare(model: ModelConfig, forecast_bytes: int, measured: MeasuredRun) -> Comparison:
    """Signed gap between forecast and measurement. Pure; raises `ValueError` if
    `measured.peak_allocated_bytes` is not positive."""
    raise NotImplementedError
