"""An in-memory CRM standing in for the real backend. It is test infrastructure, not the exercise:
extend the data as your scenarios need.

Its methods are async, like a real client. `latency` delays every call and `fail_next(n)` makes
the next `n` calls raise `ConnectionError`, so timeouts and retries can be tested.
`lose_next_responses(n)` makes the next `n` calls do their work and *then* raise, like a
response lost on the way back: a naive retry of a write then creates a duplicate.
"""

from __future__ import annotations

import asyncio
from dataclasses import dataclass, field
from decimal import Decimal
from typing import Literal

OrderStatus = Literal["pending", "paid", "shipped", "delivered", "cancelled"]


@dataclass(frozen=True, slots=True)
class Customer:
    id: str
    name: str
    email: str


@dataclass(frozen=True, slots=True)
class Order:
    id: str
    customer_id: str
    status: OrderStatus
    total: Decimal


@dataclass(frozen=True, slots=True)
class Product:
    sku: str
    name: str
    price: Decimal
    in_stock: bool


@dataclass(frozen=True, slots=True)
class Ticket:
    id: str
    customer_id: str
    subject: str
    body: str
    created_by: str


@dataclass
class FakeCrm:
    customers: dict[str, Customer] = field(default_factory=dict)
    orders: dict[str, Order] = field(default_factory=dict)
    products: dict[str, Product] = field(default_factory=dict)
    tickets: dict[str, Ticket] = field(default_factory=dict)
    latency: float = 0.0  # seconds added to every call
    calls: int = 0
    _failures_left: int = 0
    _lost_responses_left: int = 0

    def fail_next(self, n: int) -> None:
        self._failures_left = n

    def lose_next_responses(self, n: int) -> None:
        self._lost_responses_left = n

    def _after_call(self) -> None:
        if self._lost_responses_left:
            self._lost_responses_left -= 1
            raise ConnectionError("response lost")

    async def _call(self) -> None:
        self.calls += 1
        if self.latency:
            await asyncio.sleep(self.latency)
        if self._failures_left:
            self._failures_left -= 1
            raise ConnectionError("CRM unavailable")

    @classmethod
    def seeded(cls) -> FakeCrm:
        crm = cls()
        for c in [
            Customer("c1", "Acme Ltd", "ops@acme.test"),
            Customer("c2", "Globex", "it@globex.test"),
        ]:
            crm.customers[c.id] = c
        for o in [
            Order("o1", "c1", "shipped", Decimal("120.00")),
            Order("o2", "c1", "pending", Decimal("35.50")),
            Order("o3", "c2", "delivered", Decimal("990.00")),
        ]:
            crm.orders[o.id] = o
        for p in [
            Product("sku-1", "USB-C cable", Decimal("9.90"), True),
            Product("sku-2", "Laptop stand", Decimal("49.00"), False),
        ]:
            crm.products[p.sku] = p
        return crm

    async def find_customers(self, query: str) -> list[Customer]:
        await self._call()
        q = query.lower()
        return [c for c in self.customers.values() if q in c.name.lower() or q in c.email]

    async def get_order(self, order_id: str) -> Order | None:
        await self._call()
        order = self.orders.get(order_id)
        self._after_call()
        return order

    async def orders_of(self, customer_id: str) -> list[Order]:
        await self._call()
        return [o for o in self.orders.values() if o.customer_id == customer_id]

    async def search_products(self, query: str) -> list[Product]:
        await self._call()
        q = query.lower()
        return [p for p in self.products.values() if q in p.name.lower()]

    async def add_ticket(self, ticket: Ticket) -> None:
        await self._call()
        self.tickets[ticket.id] = ticket
        self._after_call()
