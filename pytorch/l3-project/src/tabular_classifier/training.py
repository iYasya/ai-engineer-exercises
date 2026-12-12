"""The hand-written training loop."""

from __future__ import annotations

from tabular_classifier.config import TrainConfig
from tabular_classifier.models import TrainingResult


def train(config: TrainConfig, *, resume: bool = False) -> TrainingResult:
    """Train an `MLP` for `config.epochs` epochs and return the loss curve.

    - Seeds everything from `config.seed`; the device comes from `resolve_device(config.device)`;
      model and every batch are moved to it, no other code mentions "cuda".
    - Each epoch: `model.train()` over the train loader, then `model.eval()` and a pass over the
      validation loader under `torch.no_grad()`; record an `EpochMetrics`.
    - After every epoch write `epoch_<n>.pt` into `config.checkpoint_dir`, and keep `best.pt` for
      the lowest validation loss.
    - With `resume=True`, load the latest `epoch_<n>.pt`, restore model, optimizer, RNG states and
      history, and continue with epoch n + 1; with no checkpoint present, raise
      `FileNotFoundError`. A resumed run must reproduce the uninterrupted loss curve within
      tolerance; per-epoch loader seeds should therefore be derived from `config.seed` and the
      epoch number.
    - `resume=False` with existing checkpoints in the folder overwrites them.
    """
    raise NotImplementedError


def overfit_one_batch(config: TrainConfig, *, steps: int = 200) -> float:
    """Sanity check before real training: fit a single train batch for `steps` optimizer steps
    and return the final loss on it (should be close to 0). Does not write checkpoints."""
    raise NotImplementedError
