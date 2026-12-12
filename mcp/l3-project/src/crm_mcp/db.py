"""SQLite-backed CRM store.

`SCHEMA` and `seeded` are test infrastructure and already work. The query methods are yours:
every statement must be a constant string with `?` placeholders, never built with f-strings or
`%`/`+` from tool arguments. There is deliberately no method that runs caller-supplied SQL.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

from crm_mcp.models import Customer, Order, OrderStatus, Ticket, TicketStatus

SCHEMA = """
CREATE TABLE customers (id TEXT PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL);
CREATE TABLE orders (
    id TEXT PRIMARY KEY, customer_id TEXT NOT NULL REFERENCES customers(id),
    status TEXT NOT NULL, total TEXT NOT NULL
);
CREATE TABLE tickets (
    id TEXT PRIMARY KEY, customer_id TEXT NOT NULL REFERENCES customers(id),
    subject TEXT NOT NULL, body TEXT NOT NULL, status TEXT NOT NULL,
    created_by TEXT NOT NULL, created_at TEXT NOT NULL
);
"""


class NotFoundError(Exception):
    """Raised when a customer, order or ticket id does not exist."""


class CrmDb:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    @classmethod
    def seeded(cls, path: str = ":memory:") -> CrmDb:
        """Create the schema (the same tables as the CRM Assistant database: customers, orders,
        tickets) and a few rows (c1 Acme, c2 Globex, three orders). Works already. To use the real
        CRM Assistant data instead, call `open` on its SQLite file."""
        conn = sqlite3.connect(path, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        conn.executescript(SCHEMA)
        conn.executemany(
            "INSERT INTO customers VALUES (?, ?, ?)",
            [("c1", "Acme Ltd", "ops@acme.test"), ("c2", "Globex", "it@globex.test")],
        )
        conn.executemany(
            "INSERT INTO orders VALUES (?, ?, ?, ?)",
            [
                ("o1", "c1", "shipped", "120.00"),
                ("o2", "c1", "pending", "35.50"),
                ("o3", "c2", "delivered", "990.00"),
            ],
        )
        conn.commit()
        return cls(conn)

    @classmethod
    def open(cls, path: str) -> CrmDb:
        """Open an existing SQLite file with the same tables (for example the CRM Assistant
        database from the tool-calling project) without creating or seeding anything. Works.
        Raises `FileNotFoundError` when the file does not exist (sqlite3 would create one)."""
        if path != ":memory:" and not Path(path).is_file():
            raise FileNotFoundError(path)
        conn = sqlite3.connect(path, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        return cls(conn)

    def search_customers(self, query: str, limit: int) -> tuple[list[Customer], bool]:
        """Customers whose name or email contains `query` (case-insensitive), at most `limit`.

        Returns `(customers, truncated)`; `truncated` is True when more rows matched. `%` and `_`
        in `query` are literal characters, not LIKE wildcards. Uses a parameterised statement.
        """
        raise NotImplementedError

    def get_customer(self, customer_id: str) -> Customer:
        """Raises `NotFoundError` for an unknown id."""
        raise NotImplementedError

    def get_orders(self, customer_id: str, status: OrderStatus | None) -> list[Order]:
        """Orders of one customer, optionally filtered by status, newest id last.

        Raises `NotFoundError` if the customer does not exist (an empty list means "no orders").
        """
        raise NotImplementedError

    def create_ticket(self, customer_id: str, subject: str, body: str, created_by: str) -> Ticket:
        """Insert an `open` ticket with a generated id and return it.

        Raises `NotFoundError` for an unknown customer.
        """
        raise NotImplementedError

    def update_ticket(
        self, ticket_id: str, status: TicketStatus | None, body: str | None
    ) -> Ticket:
        """Change status and/or body (None = leave as is) and return the updated ticket.

        Raises `NotFoundError` for an unknown ticket and `ValueError` if both arguments are None.
        """
        raise NotImplementedError
