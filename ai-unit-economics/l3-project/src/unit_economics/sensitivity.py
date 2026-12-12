"""Sensitivity of margin to the model price and to heavy-user growth."""

from __future__ import annotations

from collections.abc import Sequence

from pydantic import BaseModel

from unit_economics.margin import Plan, PlanMargin
from unit_economics.models import LogEntry
from unit_economics.pricing import PriceTable


class Scenario(BaseModel):
    name: str
    model_price_factor: float = 1.0  # 0.5 .. 1.5 for +/-50%
    top_decile_usage_factor: float = 1.0  # 3.0 for 3x usage of the top decile


class ScenarioResult(BaseModel):
    scenario: Scenario
    margin: PlanMargin


def run_scenario(
    entries: Sequence[LogEntry],
    prices: PriceTable,
    plan: Plan,
    scenario: Scenario,
    *,
    month: str,
) -> ScenarioResult:
    """Recompute the plan margin: scale every price by `model_price_factor` and the cost of the
    users in the top 10% by monthly cost by `top_decile_usage_factor`. Does not mutate inputs."""
    raise NotImplementedError


def default_scenarios() -> list[Scenario]:
    """Baseline, price -50%, price +50%, top decile x3, and price +50% with top decile x3."""
    raise NotImplementedError
