"""Model Registry: register with a signature, promote the `champion` alias on a clear win."""

from __future__ import annotations

from mlflow import MlflowClient

from experiment_platform.models import PromotionDecision

CHAMPION = "champion"


def register_run_model(client: MlflowClient, run_id: str, model_name: str) -> str:
    """Register the model artifact of `run_id` under `model_name`; return the new version.

    Raises `ValueError` if the logged model has no signature (an unsigned model must not enter
    the registry) and `LookupError` if the run has no model.
    """
    raise NotImplementedError


def promote_if_better(
    client: MlflowClient,
    model_name: str,
    candidate_version: str,
    *,
    metric: str = "roc_auc",
    margin: float,
    alias: str = CHAMPION,
) -> PromotionDecision:
    """Move `alias` to `candidate_version` only if its `metric` beats the current champion's by
    strictly more than `margin` (higher is better). With no champion yet the candidate is
    promoted. Metrics come from each version's source run. Idempotent: the champion itself as
    candidate changes nothing. Always returns the decision, with a human-readable `reason`.
    """
    raise NotImplementedError
