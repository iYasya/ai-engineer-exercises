"""Model Registry: register with a signature, promote the `champion` alias on a clear win.

The promotion script is `python -m experiment_platform.registry` (see `main`)."""

from __future__ import annotations

from collections.abc import Sequence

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


def main(argv: Sequence[str] | None = None) -> int:
    """The promotion script: `python -m experiment_platform.registry MODEL_NAME CANDIDATE_VERSION
    --margin 0.005 [--metric roc_auc] [--alias champion]`. Builds an `MlflowClient` for the
    tracking URI in `MLFLOW_TRACKING_URI`, calls `promote_if_better`, prints the decision's
    `reason` and returns 0 whether or not the alias moved (a rejected candidate is not an error);
    returns 2 on bad arguments."""
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
