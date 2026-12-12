"""Tenant identity and plans. Every other module takes a `TenantContext`, never a bare string."""

from __future__ import annotations

from contextvars import ContextVar
from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True, slots=True)
class Plan:
    name: str
    tokens_per_minute: int
    tokens_per_day: int
    requests_per_minute: int
    allowed_models: frozenset[str]
    # The `max_tokens` cap of one call. Thinking counts toward it and cannot be turned off on
    # Opus 5.5, so a plan that allows the large model needs ~16000; lower `effort`, not this cap,
    # to save tokens.
    max_output_tokens: int = 16_000


@dataclass(frozen=True, slots=True)
class TenantContext:
    tenant_id: str
    plan: Plan
    request_id: str


class TenantDirectory(Protocol):
    def get(self, tenant_id: str) -> Plan | None:
        """The tenant's plan, or None for an unknown tenant."""
        ...

    def tenant_for_key(self, api_key: str) -> str | None:
        """The tenant an API key belongs to, or None for an unknown key."""
        ...


class UnknownTenant(Exception):
    """The caller's tenant is not registered (HTTP 401/403 at the API edge)."""


_current: ContextVar[TenantContext | None] = ContextVar("current_tenant", default=None)


def set_current(ctx: TenantContext) -> None:
    _current.set(ctx)


def current() -> TenantContext:
    """Return the tenant of the running request or job.

    Raises `LookupError` when no tenant is set: code that touches tenant data must fail loudly
    instead of falling back to a default tenant.
    """
    ctx = _current.get()
    if ctx is None:
        raise LookupError("no tenant context set")
    return ctx


def resolve_tenant(
    directory: TenantDirectory, api_key_tenant_id: str, request_id: str
) -> TenantContext:
    """Build the context for an authenticated caller.

    The tenant id comes from the credential, never from the request body or a header the
    client controls. Raises `UnknownTenant` if the directory has no plan for it.
    """
    raise NotImplementedError
