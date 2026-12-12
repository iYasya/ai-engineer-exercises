"""Configuration from environment variables (prefix `DOCDATA_`, `.env` supported)."""

from __future__ import annotations

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="DOCDATA_", env_file=".env", env_ignore_empty=True, extra="ignore"
    )

    database_url: str = "postgresql+asyncpg://docdata:docdata@localhost:5432/docdata"
    echo_sql: bool = False
