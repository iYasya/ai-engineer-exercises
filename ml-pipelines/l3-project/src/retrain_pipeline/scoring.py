from __future__ import annotations

from datetime import date

from retrain_pipeline.protocols import ModelRegistry, PredictionStore


def batch_score(
    score_date: date,
    store: PredictionStore,
    registry: ModelRegistry,
    alias: str = "champion",
) -> int:
    """Load the model behind `alias` (raise `LookupError` if unset), score every row from
    `store.read_entities(score_date)` with `features.build_matrix(rows, model.feature_params)`,
    and upsert `Prediction`s that carry the resolved `model_version`. Return the rows written.
    Running it again for the same date must not create duplicate rows. An empty input writes
    nothing and returns 0."""
    raise NotImplementedError


def main(argv: list[str] | None = None) -> int:
    """Container entry point: `--date YYYY-MM-DD`, DSN from the `DATABASE_URL` env var, model
    registry folder from `MODEL_REGISTRY_DIR`. Builds `adapters.PostgresPredictionStore` and
    `adapters.FileModelRegistry` and calls `batch_score`.
    Exit code 0 on success, non-zero on failure."""
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
