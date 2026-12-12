"""Fixtures (working). `mint_token` signs HS256 JWTs the way the test authorization server
would; `mcp_client` connects to a server in memory, with no process and no network."""

from __future__ import annotations

import time
from collections.abc import AsyncIterator, Callable, Sequence

import jwt
import pytest
from mcp import Client

from crm_mcp.config import SCOPE_READ, SCOPE_WRITE, Settings
from crm_mcp.db import CrmDb
from crm_mcp.server import create_server

TODO = "not written yet"


@pytest.fixture
def settings() -> Settings:
    return Settings()


@pytest.fixture
def db() -> CrmDb:
    return CrmDb.seeded()


@pytest.fixture
def mint_token(settings: Settings) -> Callable[..., str]:
    """`mint_token(scopes=[...], audience=..., subject="u1", ttl=3600)`; the defaults give a
    valid token for this server. Pass another `audience` or a negative `ttl` for bad tokens."""

    def mint(
        *,
        scopes: Sequence[str] = (SCOPE_READ, SCOPE_WRITE),
        audience: str | None = None,
        subject: str = "u1",
        ttl: int = 3600,
    ) -> str:
        now = int(time.time())
        claims = {
            "iss": settings.issuer_url,
            "aud": audience or settings.resource_url,
            "sub": subject,
            "scope": " ".join(scopes),
            "iat": now,
            "exp": now + ttl,
        }
        return jwt.encode(claims, settings.jwt_secret, algorithm="HS256")

    return mint


@pytest.fixture
async def mcp_client(db: CrmDb, settings: Settings) -> AsyncIterator[Client]:
    """In-memory client on a server without the HTTP auth layer (`with_auth=False`)."""
    async with Client(create_server(db, settings, with_auth=False)) as client:
        yield client
