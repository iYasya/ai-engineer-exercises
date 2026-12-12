"""Publishing the dataset and the model with a model card."""

from __future__ import annotations

from pathlib import Path

from ticket_classifier.hub import HubClient
from ticket_classifier.models import ModelCardData


def render_model_card(data: ModelCardData) -> str:
    """Markdown model card (with YAML front matter) containing: test-split metrics (macro F1,
    accuracy, number of examples), the data description with dataset id and pinned revision, the
    hyperparameters and the known limitations.

    Raises `ValueError` when `limitations` or `data_description` is empty, or when the metrics
    are not from the `test` split.
    """
    raise NotImplementedError


def publish_run(
    hub: HubClient,
    *,
    dataset_repo: str,
    dataset_dir: Path,
    model_repo: str,
    model_dir: Path,
    card: ModelCardData,
) -> tuple[str, str]:
    """Push the dataset, then the model with its rendered card, both private.

    Returns `(dataset_revision, model_revision)` commit hashes. Do not push the model when the
    card cannot be rendered.
    """
    raise NotImplementedError
