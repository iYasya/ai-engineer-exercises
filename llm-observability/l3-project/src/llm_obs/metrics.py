"""Latency, token and cost metrics with low-cardinality attributes."""

from __future__ import annotations

from opentelemetry.metrics import Meter

from llm_obs.config import PriceConfig
from llm_obs.models import LlmRequest, LlmResponse

# Allowed metric attributes. Anything else (user_id, request id, prompt) is high-cardinality and
# belongs on spans only.
METRIC_ATTRIBUTES = frozenset({"model", "feature", "status", "provider"})


class LlmMetrics:
    """Owns the instruments:

    - `gen_ai.client.operation.duration` histogram, seconds
    - `gen_ai.client.operation.time_to_first_chunk` histogram, seconds (streaming only)
    - `gen_ai.client.token.usage` histogram with an extra `gen_ai.token.type` = input | output
    - `llm.cost` counter, USD (cost is a counter so Grafana can `increase()` it per day)

    Every recording uses attributes `model`, `feature`, `status` ("ok" or the `error_type`) and
    `provider`, exactly `METRIC_ATTRIBUTES` (plus `gen_ai.token.type` on the token histogram).
    """

    def __init__(self, meter: Meter, prices: PriceConfig) -> None:
        raise NotImplementedError

    def record_call(
        self,
        request: LlmRequest,
        *,
        provider: str,
        duration_s: float,
        response: LlmResponse | None,
        error_type: str | None = None,
        ttfc_s: float | None = None,
    ) -> None:
        """Record one finished call. On error there is no response: record duration (status =
        error_type) and skip tokens and cost. `provider` is passed explicitly (usually
        `client.provider`) because a failed call has no response to read it from, and the error
        rate per provider needs it. On success record tokens and cost, where the cost comes from
        the price config looked up by `request.model`. `request.user_id` is never an attribute."""
        raise NotImplementedError
