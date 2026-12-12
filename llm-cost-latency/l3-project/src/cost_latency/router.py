"""Model routing: small model by default, large model on validation failure."""

from __future__ import annotations

from collections.abc import Callable
from datetime import datetime

from cost_latency.models import (
    ExtractionFeature,
    ExtractionRequest,
    ExtractionResult,
    ModelConfig,
)
from cost_latency.pricing import PriceTable
from cost_latency.usage import UsageRecorder


class ModelRouter:
    """Implements the same `extract` shape as `ExtractionFeature` (without the `model` argument).

    Flow: call the small model; on `ValidationFailed` call the large model once; if that also
    fails, re-raise `ValidationFailed`. Both attempts are recorded (the second with
    `escalated=True`) so cost reports include the wasted small call: a failed attempt is
    recorded from the `usage`/`latency_s` the `ValidationFailed` carries. Errors other than
    `ValidationFailed` (timeouts, API errors) are NOT escalated: they propagate. The returned
    `ExtractionResult.model` is the model that produced the accepted answer.
    """

    def __init__(
        self,
        feature: ExtractionFeature,
        *,
        models: ModelConfig,
        prices: PriceTable,
        recorder: UsageRecorder,
        now: Callable[[], datetime],
    ) -> None:
        raise NotImplementedError

    async def extract(self, request: ExtractionRequest) -> ExtractionResult:
        raise NotImplementedError
