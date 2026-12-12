"""Server configuration (working code): a frozen dataclass read from `CRM_MCP_*` variables."""

from __future__ import annotations

import os
from dataclasses import dataclass, field

SCOPE_READ = "crm:read"
SCOPE_WRITE = "crm:write"

# The model of your own client (`client.py`): one short tool-use loop where answer quality
# matters, so Opus. On Opus 5.5 thinking cannot be disabled and counts toward `max_tokens`
# (~16000, steer with `effort`); no `temperature`.
CLIENT_MODEL: str = os.environ.get("CRM_MCP_CLIENT_MODEL", "claude-opus-5-5")


@dataclass(frozen=True, slots=True)
class Settings:
    database_path: str = ":memory:"
    # OAuth: the authorization server that issues tokens, and this server's own resource URL.
    issuer_url: str = "https://auth.example.test"
    resource_url: str = "https://crm-mcp.example.test/mcp"
    jwt_secret: str = "dev-only-secret"  # stands in for the authorization server's signing key
    allowed_origins: tuple[str, ...] = field(default=("http://localhost:3000",))
    allowed_hosts: tuple[str, ...] = field(default=("localhost:8000", "127.0.0.1:8000"))

    @classmethod
    def from_env(cls) -> Settings:
        d = cls()
        return cls(
            database_path=os.environ.get("CRM_MCP_DB", d.database_path),
            issuer_url=os.environ.get("CRM_MCP_ISSUER", d.issuer_url),
            resource_url=os.environ.get("CRM_MCP_RESOURCE_URL", d.resource_url),
            jwt_secret=os.environ.get("CRM_MCP_JWT_SECRET", d.jwt_secret),
        )
