"""Gross margin per plan and the break-even usage of a flat seat."""

from __future__ import annotations

from pydantic import BaseModel


class Plan(BaseModel):
    name: str
    seat_price_usd_per_month: float
    seats: int = 1


class PlanMargin(BaseModel):
    plan: str
    revenue_usd: float
    variable_cost_usd: float  # inference + retrieval + review, no fixed costs
    gross_margin_usd: float
    gross_margin_pct: float


def plan_margin(plan: Plan, variable_cost_usd: float) -> PlanMargin:
    """Revenue = seat price * seats. Raises `ValueError` if revenue is not positive."""
    raise NotImplementedError


def breakeven_tasks_per_user(plan: Plan, cost_per_successful_task_usd: float) -> float:
    """Monthly tasks per seat at which variable cost equals the seat price. Raises `ValueError`
    on a non-positive task cost."""
    raise NotImplementedError


def users_above_breakeven(costs: dict[str, float], plan: Plan) -> list[str]:
    """User ids whose monthly cost exceeds their seat price, highest cost first."""
    raise NotImplementedError
