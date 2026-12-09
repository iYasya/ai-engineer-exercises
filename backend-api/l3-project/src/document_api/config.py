"""Configuration from environment variables (prefix `DOCAPI_`, `.env` supported)."""

from __future__ import annotations

from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="DOCAPI_", env_file=".env", env_ignore_empty=True, extra="ignore"
    )

    database_url: str = "postgresql+asyncpg://docapi:docapi@localhost:5432/docapi"
    jwt_secret: SecretStr = SecretStr("change-me")
    jwt_algorithm: str = "HS256"
    access_token_minutes: int = 30
    storage_dir: Path = Path("./data/files")
    max_upload_bytes: int = 10 * 1024 * 1024
    log_level: str = "INFO"
