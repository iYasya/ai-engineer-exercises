"""Fake backends standing in for the knowledge base, the order API and the helpdesk. They are
test infrastructure, not the exercise, and already work; extend the data to fit your scenarios.

- `KnowledgeBase.search` is keyword search over the 10 Markdown FAQ files from Task 7 (punctuation
  and a few stopwords ignored); `from_directory` loads them from `data/faq/*.md`. Swap in vector
  search behind the same `search` signature if you have done vector-search; the tests only need the
  interface. `seeded()` is a three-article set for unit tests.
- `FakeOrdersApi` records every critical write in `executed`, so a test can prove that nothing ran
  before approval. `fail_next(n)` makes the next `n` calls raise `ConnectionError`.
- `FakeHelpdesk` creates tickets in memory.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from decimal import Decimal
from pathlib import Path

_STOPWORDS = frozenset(
    ["a", "an", "and", "are", "be", "can", "do", "does", "i", "is", "it", "my", "of", "the", "to"]
)


def _words(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", text.lower())) - _STOPWORDS


@dataclass(frozen=True, slots=True)
class Article:
    id: str
    title: str
    body: str


@dataclass
class KnowledgeBase:
    articles: list[Article] = field(default_factory=list)

    @classmethod
    def seeded(cls) -> KnowledgeBase:
        return cls(
            [
                Article("kb1", "Shipping times", "Standard shipping takes 3-5 business days."),
                Article("kb2", "Refund policy", "Refunds are possible within 30 days of delivery."),
                Article("kb3", "Changing an order", "Orders can be changed until they ship."),
            ]
        )

    @classmethod
    def from_directory(cls, directory: Path) -> KnowledgeBase:
        """Load every `*.md` file in `directory` (sorted by name) as an `Article`: id is the file
        stem, title is the first `# ` heading (the stem if there is none), body is the rest.
        Raises `FileNotFoundError` when the directory does not exist."""
        raise NotImplementedError

    def search(self, query: str, k: int = 3) -> list[Article]:
        words = _words(query)
        scored = [(len(words & _words(f"{a.title} {a.body}")), a) for a in self.articles]
        return [a for score, a in sorted(scored, key=lambda p: -p[0])[:k] if score > 0]


@dataclass(frozen=True, slots=True)
class OrderRecord:
    id: str
    customer_id: str
    status: str  # pending | shipped | delivered
    total: Decimal


@dataclass
class FakeOrdersApi:
    orders: dict[str, OrderRecord] = field(default_factory=dict)
    executed: list[tuple[str, str]] = field(default_factory=list)  # (kind, order_id) of writes
    _failures_left: int = 0

    @classmethod
    def seeded(cls) -> FakeOrdersApi:
        api = cls()
        for o in [
            OrderRecord("o1", "c1", "delivered", Decimal("120.00")),
            OrderRecord("o2", "c1", "pending", Decimal("35.50")),
            OrderRecord("o3", "c2", "shipped", Decimal("990.00")),
        ]:
            api.orders[o.id] = o
        return api

    def fail_next(self, n: int) -> None:
        self._failures_left = n

    def _call(self) -> None:
        if self._failures_left:
            self._failures_left -= 1
            raise ConnectionError("orders API unavailable")

    async def get_order(self, order_id: str) -> OrderRecord | None:
        self._call()
        return self.orders.get(order_id)

    async def refund(self, order_id: str, amount: Decimal) -> None:
        self._call()
        self.executed.append(("refund", order_id))

    async def change_order(self, order_id: str, changes: dict[str, str]) -> None:
        self._call()
        self.executed.append(("change_order", order_id))


@dataclass
class FakeHelpdesk:
    tickets: dict[str, str] = field(default_factory=dict)  # ticket id -> summary

    async def create_ticket(self, customer_id: str, summary: str) -> str:
        ticket_id = f"t{len(self.tickets) + 1}"
        self.tickets[ticket_id] = f"{customer_id}: {summary}"
        return ticket_id
