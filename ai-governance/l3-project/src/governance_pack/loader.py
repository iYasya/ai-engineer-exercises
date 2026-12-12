"""Reading a pack from disk."""

from __future__ import annotations

from pathlib import Path

from governance_pack.models import GovernancePack


def load_pack(path: Path) -> GovernancePack:
    """Parse the JSON file at `path` into a `GovernancePack`.

    Raises `FileNotFoundError` if the file is missing and `pydantic.ValidationError` if the
    content does not match the model. No network access.
    """
    raise NotImplementedError
