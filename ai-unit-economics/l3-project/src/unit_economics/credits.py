"""Credits plan: features priced in credits from measured cost; usage reported to a meter
(Stripe meters in test mode in the live path)."""

from __future__ import annotations

from typing import Protocol

from pydantic import BaseModel


class FeatureCost(BaseModel):
    feature: str
    measured_cost_usd: float  # e.g. cost per successful task


class CreditPlan(BaseModel):
    credit_price_usd: float
    credits_per_feature: dict[str, int]
    target_margin: float  # 0..1


def credits_for_feature(cost: FeatureCost, *, credit_price_usd: float, target_margin: float) -> int:
    """Smallest whole number of credits whose revenue covers the cost at the target margin:
    credits * credit_price * (1 - target_margin) >= measured cost. Raises `ValueError` for a
    non-positive price or a margin outside [0, 1)."""
    raise NotImplementedError


def credit_price_for_margin(
    costs: list[FeatureCost], credits_per_feature: dict[str, int], *, target_margin: float
) -> float:
    """The lowest credit price at which every feature reaches `target_margin`.
    Raises `ValueError` if a feature has no credit mapping or the margin is outside [0, 1)."""
    raise NotImplementedError


class MeterSink(Protocol):
    """Where usage goes. The live implementation wraps Stripe meter events (test mode)."""

    def report(self, *, customer_id: str, credits: int, idempotency_key: str) -> None: ...


class FakeMeterSink:
    """Working test double: records reports and ignores a repeated idempotency key."""

    def __init__(self) -> None:
        self.reports: list[tuple[str, int, str]] = []

    def report(self, *, customer_id: str, credits: int, idempotency_key: str) -> None:
        if any(key == idempotency_key for _, _, key in self.reports):
            return
        self.reports.append((customer_id, credits, idempotency_key))


class StripeMeterSink:
    """`MeterSink` on Stripe Billing meter events, test mode only (used by the live test).

    Add the `stripe` package to the dependencies when you implement it (it is not locked here,
    so nothing imports it yet).
    """

    def __init__(self, api_key: str, *, event_name: str) -> None:
        """`api_key` must be a test-mode secret key (`sk_test_...`), else `ValueError`.
        `event_name` is the meter's event name configured in the Stripe dashboard."""
        raise NotImplementedError

    def report(self, *, customer_id: str, credits: int, idempotency_key: str) -> None:
        """Create one meter event: `event_name`, payload `stripe_customer_id` and `value`
        (credits as a string), and `identifier=idempotency_key` so Stripe drops a duplicate."""
        raise NotImplementedError


def report_usage(
    sink: MeterSink, plan: CreditPlan, *, customer_id: str, feature: str, task_id: str
) -> int:
    """Report the credits of one completed task and return them. The idempotency key derives
    from `task_id`, so a retry never double-bills. Raises `KeyError` for an unmapped feature."""
    raise NotImplementedError
