"""Tool contracts: argument models, specs and the definitions sent to the model."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Literal

from pydantic import BaseModel, Field


class FindCustomerArgs(BaseModel):
    query: str = Field(min_length=2, description="Part of the customer's name or email")


class GetCustomerOrdersArgs(BaseModel):
    customer_id: str


class GetOrderStatusArgs(BaseModel):
    order_id: str


class CreateSupportTicketArgs(BaseModel):
    customer_id: str
    subject: str = Field(min_length=3, max_length=200)
    body: str = Field(min_length=1, max_length=5000)
    idempotency_key: str = Field(
        min_length=8, description="Same key for a retry of the same request"
    )


class SearchProductsArgs(BaseModel):
    query: str = Field(min_length=2)
    in_stock_only: bool = False


@dataclass(frozen=True, slots=True)
class ToolSpec:
    name: str
    description: str
    args_model: type[BaseModel]
    kind: Literal["read", "write"]  # reads retry freely; writes only with an idempotency key
    timeout: float = 2.0  # seconds per attempt
    max_retries: int = 2  # 3 attempts = 1 + 2 retries


TOOLS: dict[str, ToolSpec] = {
    spec.name: spec
    for spec in [
        ToolSpec("find_customer", "TODO: when to use, what it returns", FindCustomerArgs, "read"),
        ToolSpec("get_customer_orders", "TODO", GetCustomerOrdersArgs, "read"),
        ToolSpec("get_order_status", "TODO", GetOrderStatusArgs, "read"),
        ToolSpec("create_support_ticket", "TODO", CreateSupportTicketArgs, "write"),
        ToolSpec("search_products", "TODO", SearchProductsArgs, "read"),
    ]
}


def tool_definitions() -> list[dict[str, Any]]:
    """`[{"name", "description", "input_schema"}]` for `messages.create(tools=...)`,
    with `input_schema` from each `args_model.model_json_schema()`."""
    raise NotImplementedError
