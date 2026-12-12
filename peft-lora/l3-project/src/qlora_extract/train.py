"""QLoRA training. `torch`, `transformers`, `peft`, `trl` live in the `train` extra: import them
inside the functions (or under `TYPE_CHECKING`) so the rest of the package works without them."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING

from .config import LoraSettings, QuantSettings, TrainConfig
from .tracking import ExperimentTracker

if TYPE_CHECKING:
    from peft import LoraConfig
    from transformers import BitsAndBytesConfig


@dataclass(frozen=True)
class TrainResult:
    adapter_dir: Path
    final_train_loss: float
    final_val_loss: float
    peak_memory_gb: float  # torch.cuda.max_memory_allocated() over the run
    mean_step_seconds: float


def build_bnb_config(quant: QuantSettings) -> BitsAndBytesConfig:
    """4-bit quantization config from `quant`: `load_in_4bit=True` plus the quant type, double
    quantization flag and compute dtype (a real `torch.dtype`, resolved from the name)."""
    raise NotImplementedError


def build_lora_config(lora: LoraSettings) -> LoraConfig:
    """`LoraConfig` for causal-LM SFT from `lora`, `bias="none"`.

    Raises `ValueError` if `target_modules` is an empty list."""
    raise NotImplementedError


def estimate_trainable_params(
    layer_shapes: list[tuple[int, int]], r: int, *, num_layers: int = 1
) -> int:
    """Hand calculation to check `print_trainable_parameters()` against.

    `layer_shapes` are `(out_features, in_features)` of the adapted linear layers in ONE block;
    each gets `A: r x in` and `B: out x r`. The total is multiplied by `num_layers`.
    Raises `ValueError` for `r <= 0` or non-positive shapes.
    """
    raise NotImplementedError


def estimate_memory_gb(num_params: int, mode: str, *, trainable_params: int = 0) -> float:
    """Rough weights + gradients + optimizer-state memory (activations excluded) for `mode` in
    {"full", "lora", "qlora"}. Document the bytes per parameter you assume: it is your
    estimate, to be compared with the measured `peak_memory_gb`.
    Raises `ValueError` for an unknown `mode`."""
    raise NotImplementedError


def train(config: TrainConfig, tracker: ExperimentTracker) -> TrainResult:
    """Run SFT with `SFTTrainer` and a `peft_config` on a 4-bit NF4 base loaded at
    `revision=config.base_model_revision` (model and tokenizer).

    Logs the flattened config as params, and train and validation loss per logged step as the
    metrics `train_loss` and `val_loss`; saves ONLY the adapter (and tokenizer) to
    `config.output_dir` and logs it as an artifact. Seeds everything from `config.seed`, so the
    same config on the same hardware reproduces the run. Needs a CUDA GPU and the `train` extra.
    Raises `RuntimeError` if CUDA is unavailable (check before downloading anything).
    """
    raise NotImplementedError


TrainFn = Callable[[TrainConfig, ExperimentTracker], TrainResult]


def sweep(
    base: TrainConfig,
    learning_rates: list[float],
    ranks: list[int],
    make_tracker: Callable[[str], ExperimentTracker],
    *,
    train_fn: TrainFn = train,
) -> list[TrainResult]:
    """Train once per (learning rate, rank) pair, each with its own `output_dir` and
    `tracker_run_name` derived from `base`, and its own tracker run from
    `make_tracker(run_name)` so runs never mix params or curves; `lora_alpha` follows your rule
    (document it). `train_fn` is injected so the grid logic is testable without a GPU.
    Results are returned in grid order, learning rate major."""
    raise NotImplementedError


def main(argv: list[str] | None = None) -> int:
    """The one-command training script: `qlora-train --config run.toml`. Loads the config,
    builds the real tracker (your choice, credentials from the environment), calls `train` and
    prints the adapter dir and the peak memory. Returns the exit code (non-zero on an invalid
    config, before anything is downloaded)."""
    raise NotImplementedError
