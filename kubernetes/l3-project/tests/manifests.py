"""Small helpers for manifest tests (working infrastructure)."""

from __future__ import annotations

from pathlib import Path
from typing import Any, cast

import yaml

ROOT = Path(__file__).resolve().parent.parent

Manifest = dict[str, Any]


def load_manifests(path: Path) -> list[Manifest]:
    """Parse every non-empty YAML document in a plain (non-templated) manifest file."""
    docs = yaml.safe_load_all(path.read_text())
    return [cast(Manifest, d) for d in docs if d]


def of_kind(manifests: list[Manifest], kind: str) -> list[Manifest]:
    return [m for m in manifests if m.get("kind") == kind]
