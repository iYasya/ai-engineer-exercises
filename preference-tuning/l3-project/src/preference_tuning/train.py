"""Stage 2: one script that trains the DPO adapter and records the run.

`torch`, `transformers`, `peft` and `trl` come from the optional `train` extra: import them inside
the functions that need them, never at module level.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Protocol

from preference_tuning.clients import Tracker
from preference_tuning.models import DatasetVersion

TrlRecord = dict[str, list[dict[str, str]]]
StepLogger = Callable[[dict[str, float], int], None]  # (logged metrics, global step)


@dataclass(frozen=True, slots=True)
class DPORunConfig:
    sft_model: str  # `settings.SFT_MODEL` plus the peft-lora adapter (merged or adapter-on-base)
    dataset: DatasetVersion
    beta: float = 0.1
    learning_rate: float = 5e-6
    epochs: int = 1
    per_device_batch_size: int = 2
    lora_r: int = 16
    lora_alpha: int = 32
    seed: int = 0
    output_dir: str = "outputs"
    extra: dict[str, str | int | float] = field(default_factory=dict)


def config_params(config: DPORunConfig) -> dict[str, str | int | float]:
    """Flat params to store with the run: every field of the config plus the dataset version,
    its pair count and `sft_model`. `beta` and the dataset version must always be present."""
    raise NotImplementedError


def build_trainer_args(config: DPORunConfig) -> dict[str, object]:
    """The keyword arguments for TRL's `DPOConfig` (beta, lr, epochs, batch size, seed,
    output dir, `report_to="none"` because tracking goes through `Tracker`). Pure: imports
    nothing heavy, so it is testable without the `train` extra."""
    raise NotImplementedError


class DpoBackend(Protocol):
    """The training step behind `run_dpo`, injected so the orchestration is testable without a
    GPU (`preference_tuning.testing.FakeDpoBackend`)."""

    def train(self, config: DPORunConfig, records: list[TrlRecord], on_log: StepLogger) -> str:
        """Train the adapter on `records`, call `on_log(metrics, step)` for every logged step and
        return the directory the adapter was saved to. Errors propagate."""
        ...


class TrlDpoBackend:
    """The real `DpoBackend`: TRL `DPOTrainer` with `DPOConfig(**build_trainer_args(config))`
    and a PEFT `LoraConfig(r=config.lora_r, lora_alpha=config.lora_alpha)` on top of
    `config.sft_model` (with `peft_config` and no `ref_model`, TRL uses the adapter-off model as
    the reference). A `TrainerCallback.on_log` forwards each log dict (`loss`,
    `rewards/margins`, `rewards/accuracies`, ...) to `on_log`. Lazy imports; needs a GPU."""

    def train(self, config: DPORunConfig, records: list[TrlRecord], on_log: StepLogger) -> str:
        raise NotImplementedError


def run_dpo(config: DPORunConfig, tracker: Tracker, backend: DpoBackend) -> str:
    """Train and return the tracker run id.

    Steps: open a run with `config_params`; load the pairs of `config.dataset` (from its `path`,
    checked against the manifest hash) and convert them with `to_trl_record`; call
    `backend.train`, forwarding every logged step to `tracker.log_metrics`, including
    `rewards/margins` and `rewards/accuracies`; register the returned adapter dir with
    `log_artifact`; always end the run, also when training fails (then re-raise).
    """
    raise NotImplementedError


def parse_args(argv: list[str]) -> DPORunConfig:
    """Parse the `dpo-train` arguments (`--dataset-root`, `--version`, `--sft-model`, `--beta`,
    ...) into a config, reading the `DatasetVersion` manifest with `dataset.load_dataset`.
    Pure apart from that read: builds no backend and no tracker, so it is testable without the
    `train` extra. Bad arguments exit via argparse (`SystemExit(2)`); an unknown version raises
    `FileNotFoundError`."""
    raise NotImplementedError


def main(argv: list[str] | None = None) -> int:
    """CLI entry point (`dpo-train`): `parse_args`, then `run_dpo` with `TrlDpoBackend` and the
    real tracker of your choice. Returns an exit code."""
    raise NotImplementedError
