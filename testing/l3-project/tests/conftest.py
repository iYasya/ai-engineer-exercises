"""Shared fixtures. Sockets are disabled for every test (`--disable-socket` in pyproject);
integration tests re-enable them for localhost only (see `integration/conftest.py`)."""

from __future__ import annotations

from pathlib import Path

import pytest
from document_api.config import Settings


@pytest.fixture
def settings(tmp_path: Path) -> Settings:
    return Settings(_env_file=None, storage_dir=tmp_path / "files", max_upload_bytes=1024)
