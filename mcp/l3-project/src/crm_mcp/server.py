"""The MCP server: tools, resources, the prompt and the HTTP app.

Primitive ownership (document it in the README): tools are model-controlled, resources are
application-controlled, prompts are user-controlled.
"""

from __future__ import annotations

from mcp.server.mcpserver import MCPServer
from mcp.server.transport_security import TransportSecuritySettings
from starlette.applications import Starlette

from crm_mcp.config import Settings
from crm_mcp.db import CrmDb
from crm_mcp.models import Customer, CustomerSearchResult, OrderList, OrderStatus, Ticket


def create_server(db: CrmDb, settings: Settings, *, with_auth: bool = True) -> MCPServer:
    """Build the server and register everything below.

    `with_auth=False` is for stdio and in-memory tests (no HTTP layer, so no token): never
    use it behind HTTP. Tools to register (typed arguments, return type = outputSchema,
    annotations as hints only: `readOnlyHint` on reads, `destructiveHint=False` on writes):

    - `search_customers(query: str, limit: int = 20) -> CustomerSearchResult` (`crm:read`)
    - `get_customer(customer_id: str) -> Customer` (`crm:read`)
    - `get_orders(customer_id: str, status: OrderStatus | None = None) -> OrderList` (`crm:read`)
    - `create_ticket(customer_id: str, subject: str, body: str) -> Ticket` (`crm:write`)
    - `update_ticket(ticket_id: str, status: ... | None, body: str | None) -> Ticket` (`crm:write`)

    Resources: `crm://customers/{customer_id}` (customer + orders as JSON), `crm://docs/guide`
    (static CRM documentation), `crm://orders/statuses` (the allowed `OrderStatus` values with a
    meaning each). Prompt: `triage_ticket(ticket_id)`.

    Execution errors (not found, bad scope, validation) must come back as `isError: true` results
    with a message the model can act on, never as JSON-RPC errors and never with a stack trace.
    Every tool call goes through `audit.logged_call`. There is no tool that accepts SQL.
    """
    raise NotImplementedError


def transport_security(settings: Settings) -> TransportSecuritySettings:
    """DNS-rebinding protection: only `settings.allowed_hosts` and `settings.allowed_origins`.

    A request with a foreign `Origin` header must be refused with 403; a request without `Origin`
    (non-browser clients) is allowed.
    """
    raise NotImplementedError


def create_http_app(server: MCPServer, settings: Settings) -> Starlette:
    """ASGI app for Streamable HTTP: `server.streamable_http_app(...)` with `transport_security`.

    Stateless (no protocol sessions) so two instances can sit behind a load balancer. Must
    publish Protected Resource Metadata and answer unauthenticated calls with 401 plus
    `WWW-Authenticate`.
    """
    raise NotImplementedError


def main() -> None:
    """CLI entry point: `--transport stdio` (default) or `--transport http --port 8000`."""
    raise NotImplementedError


__all__ = [
    "Customer",
    "CustomerSearchResult",
    "OrderList",
    "OrderStatus",
    "Ticket",
    "create_http_app",
    "create_server",
    "main",
    "transport_security",
]
