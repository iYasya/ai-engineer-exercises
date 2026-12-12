"""Training configuration: one file fully determines a run, so one command reproduces it."""

from __future__ import annotations

from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

# Model ids live here, not inside calls. The API model is the main comparison system, where
# quality matters, so it stays on Opus 5.5 (no bulk Haiku role in this project). Nothing in the
# scaffold reads an environment variable: if you want a per-run override, read `QLORA_API_MODEL`
# yourself where you build `AnthropicExtractor` (your evaluation entry point) and fall back to this.
API_MODEL = "claude-opus-5-5"


class LoraSettings(BaseModel):
    """The `LoraConfig` knobs the project varies."""

    model_config = ConfigDict(extra="forbid")

    r: int = Field(gt=0)
    lora_alpha: int = Field(gt=0)
    lora_dropout: float = Field(ge=0.0, lt=1.0)
    target_modules: list[str] | Literal["all-linear"]


class QuantSettings(BaseModel):
    """The `BitsAndBytesConfig` knobs: 4-bit NF4 base, optional double quantization."""

    model_config = ConfigDict(extra="forbid")

    quant_type: Literal["nf4", "fp4"]
    double_quant: bool
    compute_dtype: Literal["bfloat16", "float16"]


class TrainConfig(BaseModel):
    """Everything `train` needs. Nothing is read from the environment except tracker credentials.

    There are deliberately no defaults for hyperparameters: the values you pick and justify
    belong in your config file, not in this code.
    """

    model_config = ConfigDict(extra="forbid")

    # Hub id of a 7-8B causal LM (`Qwen/Qwen2.5-7B-Instruct`), resolved only by `train`
    base_model: str
    base_model_revision: str  # commit hash (or tag) of `base_model`, passed as `revision=`
    train_file: Path  # JSONL of `Example`, from the "Fine-tuning data" skill
    val_file: Path
    output_dir: Path  # the adapter and tokenizer are saved here, never the base weights
    lora: LoraSettings
    quant: QuantSettings
    learning_rate: float = Field(gt=0)
    num_epochs: float = Field(gt=0)
    per_device_batch_size: int = Field(gt=0)
    gradient_accumulation_steps: int = Field(gt=0)
    max_length: int = Field(gt=0)
    gradient_checkpointing: bool
    seed: int
    tracker_run_name: str


def load_config(path: Path) -> TrainConfig:
    """Parse a TOML file into a `TrainConfig`.

    Raises `FileNotFoundError` if `path` does not exist and `pydantic.ValidationError` on a
    missing, unknown or invalid field (so a typo never silently falls back to a default).
    """
    raise NotImplementedError
