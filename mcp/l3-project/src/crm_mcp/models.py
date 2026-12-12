"""Pydantic models. Tool return types become each tool's `outputSchema`, so keep them precise."""

from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel

OrderStatus = Literal["pending", "paid", "shipped", "delivered", "cancelled"]
TicketStatus = Literal["open", "in_progress", "resolved"]


class Customer(BaseModel):
    id: str
    name: str
    email: str


class Order(BaseModel):
    id: str
    customer_id: str
    status: OrderStatus
    total: Decimal


class Ticket(BaseModel):
    id: str
    customer_id: str
    subject: str
    body: str
    status: TicketStatus
    created_by: str
    created_at: datetime


class CustomerSearchResult(BaseModel):
    customers: list[Customer]
    truncated: bool


class OrderList(BaseModel):
    orders: list[Order]
